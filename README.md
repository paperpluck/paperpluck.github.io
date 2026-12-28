# PaperPluck

A free daily reading page for AI research: https://paperpluck.github.io

`collector/` gathers and ranks the papers every night in GitHub Actions and writes `data/`. Summaries come from a small open model that runs inside the same job, so there is no paid service and no key. Settings are in `collector/config.json`. Run `python collector/test_collect.py` to test.
