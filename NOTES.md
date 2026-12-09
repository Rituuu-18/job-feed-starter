# Notes
- Broke: `normalize_city` looked up aliases case-sensitively ("Bangalore" missed); `min_years` used the last number so "0-2 yrs" read as 2; `dedupe` compared raw strings, so case/alias variants (pune/PUNE, Delhi/New Delhi) survived.
- Changed: alias lookup uses `.lower()`; `min_years` takes the first number; dedupe key is lowercased company + title + normalized city.
- Added: `search(jobs, city, role_contains, fresher_only)` (newest first), `server.py` (stdlib `GET /jobs?city=&q=`) and `api/jobs.py` + `vercel.json` for Vercel.
- Live: https://job-feed-starter-two.vercel.app/jobs?city=Pune&q=analyst (temporary Vercel deploy, may expire).
- Threw away: Flask/FastAPI (would add a dependency for one route).
- Not done: frontend track, and no tests of my own for `search()`. Locally I could not curl the server, so I checked `search()` directly, then checked the live URL: /jobs gives 164 posts, city=bangalore gives 23.
- Unsure: the utm test passes because URL is not in the dedupe key; I did not strip query params.
