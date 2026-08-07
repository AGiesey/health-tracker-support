# Training Log

_Companion to the health profile. The profile holds stable reference (baselines, gear, approach). This doc holds two things: the reusable workout designs the coach writes, and the chronological record of what I actually did._

## How this works
- **Effort log** — every activity I record on Garmin (walk, swim, row, strength, mixed — all of it) gets copied here by the git repo's script. This is the performance record: HR, calories, distance/time, plus how it felt.
- **Session library** — when the coach designs a workout (any modality), its specifics get saved here so we can reuse and progress it. Garmin captures the effort of a session but never its design (movements, loads, intervals, structure) — that's what the library preserves.
- **Linking the two** — an effort-log entry can name the session it came from (e.g. `Session: Pull + Core v1`), so over time we can see the same workout getting easier or heavier. Optional; the script's raw Garmin lines are valid without it.
- **Convention:** newest effort entry at top; the library grows as we build workouts.

## Effort log (newest at top)
```
- YYYY-MM-DD — [Activity], [dist] mi in [HH:MM:SS], avg HR __, max HR __, __ cal. [Session: __] Felt: __
```
- 2026-08-06 — Cardio, 0.00 mi in 00:00:00, avg HR 127, max HR 160, 451 cal. Felt: Good - I did 20 minute stationary bike, 4 supersets of bench x10 35lb dumbbels and 10x goblet squats 1 35lb dumbbell then I did a lot of core
- 2026-08-06 — Cardio, 0.00 mi in 00:00:00, avg HR 127, max HR 160, 451 cal. Felt: Good, a little hard - I did the Pull + Core v1 - upper-body pull + core and I didnt do all of the core
- 2026-08-04 — Livingston County Golf, 5.27 mi in 00:51:30, avg HR 121, max HR 156, 621 cal. Felt: 
- 2026-08-04 — Livingston County Golf, 4.18 mi in 01:04:45, avg HR 114, max HR 151, 816 cal. Felt: 
- 2026-08-02 — Cardio, 0.00 mi in 00:00:00, avg HR 126, max HR 184, 326 cal. Felt: 
- 2026-08-01 — Howell Walking, 1.16 mi in 00:20:37, avg HR 107, max HR 114, 144 cal. Felt: Good
- 2026-07-31 — Cardio, 0.00 mi in 00:00:00, avg HR 132, max HR 164, 381 cal. Felt: pretty good
- 2026-07-30 — Howell Walking, 0.68 mi in 00:13:04, avg HR 104, max HR 112, 85 cal. Felt: easy
- 2026-07-28 — Howell Walking, 0.69 mi in 00:12:44, avg HR 97, max HR 107, 84 cal. Felt: easy
- 2026-07-27 — Howell Walking, 0.71 mi in 00:13:57, avg HR 97, max HR 104, 88 cal. Felt: easy
- 2026-07-23 — Howell Walking, 0.67 mi in 00:13:07, avg HR 96, max HR 108, 81 cal. Felt: easy

## Session library (reusable workout designs)

### Pull + Core v1 — upper-body pull + core (~30–45 min)
Gear: bench, dumbbells, TRX, bands, rower
- **Warm-up:** easy row 5 min; band pull-aparts 2×15
- **Pull** (rest 60–90s):
  - Chest-supported DB row — 3×10–12
  - TRX row — 3×10–12
  - Bent-over DB rear-delt fly — 2×12–15
  - Band face-pull — 2×15 (superset with the fly)
  - DB hammer curl — 2–3×10–12
- **Core** (2–3 rounds): dead bug 8–10/side · bird dog 8–10/side · Pallof press 10–12/side · plank 20–40s · suitcase carry 30–40s/side
- **Optional finisher:** 10–15 min easy Zone 2 row
- **Notes:** breathe through the reps (no breath-holding — matters for BP); core moves are flat-and-controlled to keep reflux quiet.

## Metric snapshots (paste periodic Garmin Connect summaries here)
- [WEEK/MONTH] — HRV avg: __ | Resting HR: __ | VO2 max: __ | avg sleep: __ | Body Battery pattern: __ | alcohol-free nights: __
