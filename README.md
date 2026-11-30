# Seven-a-Side

Daily football trivia for friends. Seven questions a day, 20 seconds each, rarer answers score more.

- `index.html`, `app.js`: the game (static, hosted on GitHub Pages)
- `config.js`: public Supabase URL and publishable key (scores and names)
- `schema.sql`: database tables and access rules
- `days/YYYY-MM-DD.json`: each day's questions (Irish date). A nightly scheduled task adds new days.
