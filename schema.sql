-- Seven-a-Side league tables. Paste into Supabase: SQL Editor > New query > Run.
create table if not exists public.players (
  id uuid primary key,
  name text not null check (char_length(name) between 2 and 24),
  created_at timestamptz not null default now()
);
create unique index if not exists players_name_lower on public.players (lower(name));

create table if not exists public.picks (
  player_id uuid not null references public.players(id) on delete cascade,
  day date not null,
  q smallint not null check (q between 0 and 6),
  guess text check (char_length(guess) <= 80),
  answer smallint not null,
  pts smallint not null check (pts between 0 and 100),
  created_at timestamptz not null default now(),
  primary key (player_id, day, q)   -- one guess per question
);

alter table public.players enable row level security;
alter table public.picks enable row level security;

-- Anyone with the link can read the table, join, and record a guess.
-- Nobody can change or delete a guess once it's in (no update/delete policies).
create policy "read players" on public.players for select to anon using (true);
create policy "join league" on public.players for insert to anon with check (true);
create policy "read picks" on public.picks for select to anon using (true);
create policy "record pick" on public.picks for insert to anon with check (day >= current_date - 1);

-- Newer Supabase projects don't give the public role table access by default.
grant select, insert on public.players to anon;
grant select, insert on public.picks to anon;

-- Square Ball (Irish sport game): same players, its own guesses table.
create table if not exists public.irish_picks (
  player_id uuid not null references public.players(id) on delete cascade,
  day date not null,
  q smallint not null check (q between 0 and 6),
  guess text check (char_length(guess) <= 80),
  answer smallint not null,
  pts smallint not null check (pts between 0 and 100),
  created_at timestamptz not null default now(),
  primary key (player_id, day, q)
);
alter table public.irish_picks enable row level security;
create policy "read irish picks" on public.irish_picks for select to anon using (true);
create policy "record irish pick" on public.irish_picks for insert to anon with check (day >= current_date - 1);
grant select, insert on public.irish_picks to anon;
