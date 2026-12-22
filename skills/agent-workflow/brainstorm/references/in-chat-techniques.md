# Query and Select Techniques

`brain.py` is optional. Use ordinary conversation when a technique lookup is not
needed. Use Python 3.11 or newer when you need exact filtering, random selection,
catalog validation, or offline selector generation.

```sh
python3 "{skill-root}/scripts/brain.py" categories
python3 "{skill-root}/scripts/brain.py" list --category deep
python3 "{skill-root}/scripts/brain.py" random --category deep -n 4
python3 "{skill-root}/scripts/brain.py" show "Five Whys"
python3 "{skill-root}/scripts/brain.py" validate
python3 "{skill-root}/scripts/brain.py" html --out /tmp/brainstorm-selector.html
```

The `list` command accepts repeated `--category` flags or `--all`. The `show`
command accepts English technique keys and localized display names. The default
catalog is `assets/brain-methods.csv`.

Use `--json` before the subcommand for structured output. Use
`--file "{skill-root}/assets/brain-methods.en.csv"` for the English catalog.

The Chinese and English CSV files must keep the same categories, stable English
technique keys, and row order. `display_name` is reader-facing; `technique_name`
is the stable query key.

`validate` checks required fields, duplicate names, detail paths, and the
Chinese/English catalog pair. It also checks that the checked-in HTML selector
matches the default catalog renderer. Run it after changing catalog data.
