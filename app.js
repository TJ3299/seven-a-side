// Seven-a-Side: daily football trivia. Static site + Supabase (scores only).
// Questions: days/<YYYY-MM-DD>.json next to this file (Irish date).
(() => {
const { SUPABASE_URL, SUPABASE_KEY } = window.SEVEN_CONFIG || {};
// Which game this page runs. The football game is the default; other games set window.SEVEN_GAME before loading this file.
const GAME = Object.assign({ table: "picks", name: "Seven-a-Side", key: "s7" }, window.SEVEN_GAME || {});
const TZ = "Europe/Dublin";
const SHOT = 20; // seconds per question
const $ = (id) => document.getElementById(id);
const dayKey = (d = new Date()) => new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" }).format(d);
const niceDate = (k) => new Date(k + "T12:00:00Z").toLocaleDateString("en-IE", { weekday: "short", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch {} },
};

let today = dayKey(), day = null, me = store.get("s7-player"), step = null, clockTimer = null;
let players = {};     // id -> name
let allPicks = [];    // {player_id, day, q, answer, pts}

// ---------- Supabase REST ----------
async function api(path, opts = {}) {
  const r = await fetch(SUPABASE_URL + "/rest/v1/" + path, {
    ...opts,
    headers: { apikey: SUPABASE_KEY, Authorization: "Bearer " + SUPABASE_KEY, "Content-Type": "application/json", ...(opts.headers || {}) },
  });
  if (!r.ok) throw new Error((await r.text()) || r.status);
  return r.status === 204 || r.status === 201 ? null : r.json();
}
async function loadScores() {
  try {
    const [ps, picks] = await Promise.all([
      api("players?select=id,name"),
      api(GAME.table + "?select=player_id,day,q,answer,pts&limit=100000"),
    ]);
    players = Object.fromEntries(ps.map((p) => [p.id, p.name]));
    allPicks = picks;
  } catch (e) { console.warn("scores", e); }
}

// ---------- answer matching ----------
const norm = (s) => String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
  .replace(/&/g, " and ").replace(/[^a-z0-9 ]+/g, " ").replace(/\b(fc|afc|cf|the)\b/g, " ").replace(/\s+/g, " ").trim();
function lev(a, b) {
  if (Math.abs(a.length - b.length) > 2) return 9;
  const m = Array.from({ length: a.length + 1 }, (_, i) => [i]);
  for (let j = 1; j <= b.length; j++) m[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
    m[i][j] = Math.min(m[i-1][j] + 1, m[i][j-1] + 1, m[i-1][j-1] + (a[i-1] === b[j-1] ? 0 : 1));
  return m[a.length][b.length];
}
function keysFor(q) {
  const keys = [], lastCount = {};
  q.answers.forEach((a) => { const w = norm(a.name).split(" "); const l = w[w.length - 1]; lastCount[l] = (lastCount[l] || 0) + 1; });
  q.answers.forEach((a, i) => {
    const full = norm(a.name);
    keys.push([full, i]);
    (a.alt || []).forEach((x) => keys.push([norm(x), i]));
    const w = full.split(" "), l = w[w.length - 1];
    if (w.length > 1 && l.length >= 4 && lastCount[l] === 1) keys.push([l, i]);
  });
  return keys;
}
function match(q, guess) {
  const g = norm(guess);
  if (!g) return -1;
  const keys = keysFor(q);
  for (const [k, i] of keys) if (k === g) return i;
  let best = -1, bestD = 9;
  for (const [k, i] of keys) {
    if (k.length < 5) continue;
    const d = lev(k, g);
    if (d <= (k.length > 9 ? 2 : 1) && d < bestD) { best = i; bestD = d; }
  }
  return best;
}
const tier = (p) => p >= 50 ? "goal" : p > 0 ? "target" : "miss";
const ICON = { goal: "⚽", target: "🥅", miss: "❌" };
const LABEL = { goal: "Goal!", target: "On target", miss: "Wide" };

// ---------- my picks ----------
function myPicks() {
  const out = [];
  allPicks.forEach((p) => { if (p.player_id === me && p.day === today) out[p.q] = { a: p.answer, p: p.pts, g: p.guess }; });
  // local copy holds the typed guess for display
  try { const loc = JSON.parse(store.get(GAME.key + "-picks-" + today) || "[]"); loc.forEach((x, i) => { if (x) out[i] = { ...(out[i] || {}), ...x }; }); } catch {}
  return out;
}
function friendsShare(qi, ai) {
  const rows = allPicks.filter((p) => p.day === today && p.q === qi);
  return rows.length ? Math.round((rows.filter((p) => p.answer === ai).length / rows.length) * 100) : 0;
}
async function savePick(qi, guess, ai, pts) {
  const loc = (() => { try { return JSON.parse(store.get(GAME.key + "-picks-" + today) || "[]"); } catch { return []; } })();
  loc[qi] = { g: guess.slice(0, 80), a: ai, p: pts };
  store.set(GAME.key + "-picks-" + today, JSON.stringify(loc));
  allPicks.push({ player_id: me, day: today, q: qi, answer: ai, pts });
  try {
    await api(GAME.table, { method: "POST", headers: { Prefer: "return=minimal" },
      body: JSON.stringify({ player_id: me, day: today, q: qi, guess: guess.slice(0, 80), answer: ai, pts }) });
  } catch (e) {
    if (!String(e.message).includes("duplicate")) $("err").textContent = "Couldn't save that answer to the league. Check your connection.";
  }
}

// ---------- name entry ----------
function renderJoin() {
  $("view-play").innerHTML = `<div class="q"><h2 class="qtext">Who's playing?</h2>
    <p class="help">Pick a name for the league table. If you've played before on another phone, type the same name to carry on.</p>
    <div class="row"><input id="name" maxlength="24" autocomplete="nickname" placeholder="Your name" aria-label="Your name"><button class="btn" id="join">Join</button></div>
    <p class="help" id="joinerr"></p></div>`;
  const go = async () => {
    const name = $("name").value.trim().replace(/\s+/g, " ");
    if (name.length < 2) { $("joinerr").textContent = "Names need at least 2 letters."; return; }
    $("join").disabled = true;
    await loadScores();
    const existing = Object.entries(players).find(([, n]) => n.toLowerCase() === name.toLowerCase());
    const uuid = () => (crypto.randomUUID ? crypto.randomUUID() : "10000000-1000-4000-8000-100000000000".replace(/[018]/g, (c) => (c ^ (crypto.getRandomValues(new Uint8Array(1))[0] & (15 >> (c / 4)))).toString(16)));
    let id = existing ? existing[0] : uuid();
    if (!existing) {
      try { await api("players", { method: "POST", headers: { Prefer: "return=minimal" }, body: JSON.stringify({ id, name }) }); players[id] = name; }
      catch (e) { $("joinerr").textContent = "Couldn't join the league just now. Try again."; $("join").disabled = false; return; }
    }
    me = id; store.set("s7-player", id);
    step = null; renderHeader(); renderPlay(); renderTable();
  };
  $("join").onclick = go;
  $("name").onkeydown = (e) => { if (e.key === "Enter") go(); };
}

// ---------- rendering ----------
function renderHeader() {
  $("date").textContent = niceDate(today);
  const t = $("theme"); t.textContent = "";
  t.append(day ? day.theme : "No quiz yet");
  const s = document.createElement("small");
  s.textContent = day ? (day.blurb || "") : "Today's questions haven't been published yet. Check back soon.";
  t.append(s);
  $("who").textContent = me && players[me] ? "· Playing as " + players[me] : "";
}
function renderPlay() {
  const v = $("view-play");
  clearInterval(clockTimer);
  if (!me) { renderJoin(); return; }
  if (!day) { v.innerHTML = `<div class="empty">No questions for ${esc(niceDate(today))} yet. They usually land just after midnight.</div>`; return; }
  const picks = myPicks();
  const N = day.questions.length;
  const answered = picks.filter(Boolean).length;
  if (step === null) step = Math.min(answered, N);
  const bar = `<div class="shots">${day.questions.map((_, i) => {
    const p = picks[i]; const c = p ? tier(p.p) : (i === step ? "now" : "");
    return `<div class="shot ${c}" title="Question ${i + 1}"></div>`; }).join("")}</div>`;

  if (step >= N) {
    const total = picks.reduce((s, x) => s + (x ? x.p : 0), 0);
    const line = day.questions.map((_, i) => ICON[tier(picks[i] ? picks[i].p : 0)]).join("");
    const goals = picks.filter((x) => x && x.p >= 50).length;
    v.innerHTML = bar + `<div class="q final">
      <div class="qnum"><span>Full time</span><span>${goals} goal${goals === 1 ? "" : "s"}</span></div>
      <div class="score">${total}</div><div class="help">points out of a possible ${N * 100}</div>
      <div class="line">${line}</div>
      <div class="row" style="justify-content:center;flex-wrap:wrap">
        <button class="btn" id="share">Share result</button>
        <button class="btn ghost" id="review">Review answers</button>
        <button class="btn ghost" id="totable">See the table</button>
      </div><p class="help" id="copied" aria-live="polite"></p></div>`;
    $("share").onclick = async () => {
      const txt = `${GAME.name} · ${niceDate(today)}\n${day.theme}\n${line}  ${total} pts\n${location.origin + location.pathname}`;
      if (navigator.share) { try { await navigator.share({ text: txt }); return; } catch {} }
      try { await navigator.clipboard.writeText(txt); $("copied").textContent = "Copied. Paste it in the group chat."; }
      catch { $("copied").textContent = txt; }
    };
    $("review").onclick = () => { step = 0; renderPlay(); };
    $("totable").onclick = () => showTab("table");
    return;
  }

  const q = day.questions[step];
  const p = picks[step];
  let body;
  if (!p) {
    body = `<div class="clock" id="clock"><div class="track"><div class="fill" id="fill"></div></div><span class="secs" id="secs">${SHOT}</span></div>
      <div class="row"><input id="guess" autocomplete="off" autocapitalize="words" placeholder="Your answer" aria-label="Your answer"><button class="btn" id="shoot">Shoot</button></div>
      <p class="help" id="tried" aria-live="polite"></p>
      <p class="help">${q.answers.length} right answers on the list. Keep guessing until you hit one or the clock runs out. Your first right answer is the one that counts.</p>`;
  } else {
    const t = tier(p.p);
    const name = p.a >= 0 ? q.answers[p.a].name : null;
    const sorted = q.answers.map((a, i) => ({ ...a, i })).sort((a, b) => b.pts - a.pts);
    body = `<div class="verdict ${t}"><span class="ico">${ICON[t]}</span>
        <div><b>${LABEL[t]}</b><span class="help">${name ? esc(name) : (p.g ? "“" + esc(p.g) + "” isn't on the list" : "Not on the list")}${p.a >= 0 ? " · " + friendsShare(step, p.a) + "% of players said this" : ""}</span></div>
        <span class="pts">+${p.p}</span></div>
      <details><summary>All ${q.answers.length} answers, rarest first</summary>
        <ul class="answers">${sorted.map((a) => `<li class="${a.i === p.a ? "mine" : ""}"><span>${esc(a.name)}</span><span class="p">${a.pts}</span><span class="f">${friendsShare(step, a.i)}% picked</span></li>`).join("")}</ul></details>
      <div class="row" style="justify-content:space-between">
        <button class="btn ghost" id="prev" ${step === 0 ? "disabled" : ""}>Back</button>
        <button class="btn" id="nextq">${step === N - 1 ? "Full time" : "Next question"}</button></div>`;
  }
  v.innerHTML = bar + `<div class="q"><div class="qnum"><span>Question ${step + 1} of ${N}</span><span>${esc(q.tag || "")}</span></div>
    <h2 class="qtext">${esc(q.prompt)}</h2>${body}</div>`;
  if (p) {
    $("nextq").onclick = () => { step++; renderPlay(); };
    $("prev").onclick = () => { step--; renderPlay(); };
    return;
  }
  const inp = $("guess"), qi = step, tried = [];
  const go = (timedOut) => {
    if (step !== qi || myPicks()[qi]) return;
    const g = inp.value.trim();
    if (!g && !timedOut) { inp.focus(); return; }
    const ai = g ? match(q, g) : -1;
    if (ai < 0 && !timedOut) {
      // Wrong: keep the clock running and let them try again.
      if (!tried.includes(g)) tried.push(g);
      $("tried").textContent = "Not on the list: " + tried.join(", ");
      inp.value = ""; inp.focus();
      inp.classList.remove("shake"); void inp.offsetWidth; inp.classList.add("shake");
      return;
    }
    clearInterval(clockTimer);
    const pts = ai >= 0 ? q.answers[ai].pts : 0;
    savePick(qi, ai >= 0 ? g : (tried[tried.length - 1] || ""), ai, pts).then(() => { if ($("view-table").hidden === false) renderTable(); });
    renderPlay(); renderTable();
  };
  // Shot clock: start time remembered per question so a reload doesn't reset it.
  const key = GAME.key + "-start-" + today + "-" + qi;
  let started = +store.get(key) || Date.now();
  store.set(key, String(started));
  const tickClock = () => {
    if (!$("secs")) { clearInterval(clockTimer); return; }
    const left = Math.max(0, SHOT - (Date.now() - started) / 1000);
    $("secs").textContent = Math.ceil(left);
    $("fill").style.width = (left / SHOT) * 100 + "%";
    $("clock").classList.toggle("low", left <= 5);
    if (left <= 0) go(true);
  };
  clockTimer = setInterval(tickClock, 250); tickClock();
  $("shoot").onclick = () => go(false);
  inp.onkeydown = (e) => { if (e.key === "Enter") go(false); };
  setTimeout(() => inp.focus({ preventScroll: true }), 0);
}
function renderTable() {
  const by = {};
  for (const p of allPicks) {
    const r = by[p.player_id] = by[p.player_id] || { uid: p.player_id, today: null, todayN: 0, todayGoals: 0, tot: 0, goals: 0, days: new Set() };
    r.tot += p.pts; if (p.pts >= 50) r.goals++; r.days.add(p.day);
    if (p.day === today) { r.today = (r.today || 0) + p.pts; r.todayN++; if (p.pts >= 50) r.todayGoals++; }
  }
  const rows = Object.values(by);
  const N = day ? day.questions.length : 7;
  const nm = (uid) => (players[uid] || "Someone") + (uid === me ? " (you)" : "");
  const todayRows = rows.filter((r) => r.today !== null).sort((a, b) => b.today - a.today);
  const seasonRows = rows.sort((a, b) => b.tot - a.tot);
  const tbl = (list, cols) => list.length ? `<table><thead><tr><th></th><th>Player</th>${cols.map((c) => `<th class="n">${c[0]}</th>`).join("")}</tr></thead><tbody>${
    list.map((r, i) => `<tr class="${r.uid === me ? "me" : ""}"><td class="rank">${i + 1}</td><td>${esc(nm(r.uid))}</td>${cols.map((c) => `<td class="n">${c[1](r)}</td>`).join("")}</tr>`).join("")}</tbody></table>`
    : `<div class="empty">Nobody has kicked off yet.</div>`;
  $("view-table").innerHTML = `<div class="lb"><h3>Today</h3>${tbl(todayRows, [["Goals", (r) => "⚽".repeat(r.todayGoals) || "–"], ["Pts", (r) => r.today + (r.todayN < N ? "*" : "")]])}
    <p class="help">* still playing</p>
    <h3>Season</h3>${tbl(seasonRows, [["Days", (r) => r.days.size], ["Goals", (r) => r.goals], ["Pts", (r) => r.tot]])}</div>`;
}
function showTab(which) {
  $("tab-play").setAttribute("aria-selected", which === "play");
  $("tab-table").setAttribute("aria-selected", which === "table");
  $("view-play").hidden = which !== "play";
  $("view-table").hidden = which !== "table";
}
$("tab-play").onclick = () => showTab("play");
$("tab-table").onclick = async () => { showTab("table"); renderTable(); await loadScores(); renderTable(); };

// ---------- day + clock ----------
async function loadDay() {
  try { const r = await fetch("days/" + today + ".json", { cache: "no-cache" }); day = r.ok ? await r.json() : null; }
  catch { day = null; }
}
async function tick() {
  const parts = Object.fromEntries(new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false }).formatToParts(new Date()).map((p) => [p.type, p.value]));
  const left = 86400 - ((+parts.hour % 24) * 3600 + +parts.minute * 60 + +parts.second);
  $("next").textContent = `Next quiz in ${Math.floor(left / 3600)}h ${String(Math.floor((left % 3600) / 60)).padStart(2, "0")}m`;
  const k = dayKey();
  if (k !== today) { today = k; step = null; await loadDay(); renderHeader(); renderPlay(); renderTable(); }
}
setInterval(tick, 20000);
setInterval(async () => { if (!$("view-table").hidden) { await loadScores(); renderTable(); } }, 30000);

(async () => {
  tick();
  if (!SUPABASE_URL || SUPABASE_URL.includes("YOUR-")) { $("view-play").innerHTML = `<div class="empty">The league isn't connected yet.</div>`; }
  await Promise.all([loadDay(), loadScores()]);
  if (me && !players[me]) { me = null; } // player was removed: ask for a name again
  renderHeader(); renderPlay(); renderTable();
})();
})();
