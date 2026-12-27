# Commands
- Check everything: `python3 scripts/check.py && python3 -m unittest discover -s tests`
- Rebuild the README practice table after changing a practice: `python3 scripts/check.py --fix`
- Validate the plugin: `claude plugin validate ./kit --strict`

# Rules
- `review/weekly.md` sets the bar for adding or changing a practice. Quality decides, never cost.
- Open a source before citing it, and say on the page when evidence comes from a vendor or a preprint.
- `kit/scripts/guard.py` is copied into other projects, so it must stay a single file with no dependencies.
