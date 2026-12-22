# Job prep plan (mirrored from fitness repo)

These files are copied from the public **[SDE2/SDE3 job prep folder](https://github.com/piyushtakale/fitness/tree/main/build-what-matters/skill-growth/sde2-sde3-job-prep)** in [piyushtakale/fitness](https://github.com/piyushtakale/fitness). That repo is your overall life/career hub; **this repo (`ds-algo`) is where DSA implementations and AM-300 tracking live.**

## Start here

1. [`00_README.md`](00_README.md) — how the 16-week plan works
2. [`00_INDEX.md`](00_INDEX.md) — full index and weekly rhythm
3. [`01_16Week_Schedule.md`](01_16Week_Schedule.md) — calendar
4. [`02_DSA_Track.md`](02_DSA_Track.md) — pattern-based DSA curriculum

HLD / system design tracks live in the [fitness job-prep folder](https://github.com/piyushtakale/fitness/tree/main/build-what-matters/skill-growth/sde2-sde3-job-prep), not in this repo.

**DSA execution:** use [`../tracking/`](../tracking/) for [AlgoMaster 300](https://algomaster.io/practice/dsa-patterns?tab=am-300) progress and [`../revision-cards/`](../revision-cards/) for review notes.

To refresh this mirror from upstream:

```bash
BASE="https://raw.githubusercontent.com/piyushtakale/fitness/main/build-what-matters/skill-growth/sde2-sde3-job-prep"
for f in 00_INDEX.md 00_README.md 01_16Week_Schedule.md 02_DSA_Track.md; do
  curl -sL "$BASE/$f" -o "job-prep/$f"
done
```