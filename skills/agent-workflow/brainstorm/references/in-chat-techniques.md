# Choose a Technique

Use plain conversation for a simple question. Respect a requested method.
Otherwise choose one that addresses the current obstacle. Switch only when
the obstacle changes or the method stops producing useful ideas.

| Need | Goal tag | Example |
| --- | --- | --- |
| Find the cause of a symptom | `diagnosis` | Five Whys |
| Discover a different direction | `novel` | Assumption Reversal |
| Get past a dead end | `unstuck` | Random Stimulation |
| Explore feature choices | `feature` | Morphological Analysis |
| Check a strategic risk | `strategy` | Failure Analysis |
| Identify dependencies | `planning` | Morphological Analysis |
| Clarify individual priorities | `personal` | Laddering |

Without tools, ask what must be true for the idea to work. Then consider
what would happen if that assumption failed. In a user-led session, let the
user supply the answers.

## Optional lookup

Open the bundled `assets/brain-selector-zh-cn.html` for offline browsing.
For exact lookup, use Python 3.11 or newer from the skill directory.

```sh
python3 scripts/brain.py categories
python3 scripts/brain.py list --category deep
python3 scripts/brain.py list --good-for diagnosis --audience solo
python3 scripts/brain.py random --good-for feature --audience group -n 4
python3 scripts/brain.py show "Five Whys"
python3 scripts/brain.py --json --file assets/brain-methods.en.csv list --all
```

Use `--json` before the command. The default catalog is `assets/brain-methods.csv`.
`show` accepts stable English keys and display names from the selected catalog.

For `list`, supply a filter or use `--all`. For `random`, filters are optional.
Repeated categories match any listed category. Other filters must also match.
Use one `--good-for` tag. Both `solo` and `group` include methods marked `either`.
Use `--audience either` for those shared methods alone.
Rows without a goal or audience tag cannot match that filter. If a custom
catalog has no goal tags, omit `--good-for`.

Request a positive count with `-n`. Random selection returns at most the
available matches without repeats. Exit code 1 means no matches for these
filters. Exit code 2 indicates invalid input, such as an unknown category.

## Catalog maintenance outside a session

Keep category, English key, goal tags, audience, and row order aligned across
both catalogs. After an authorized catalog edit, regenerate the offline page
with `python3 scripts/brain.py html --out assets/brain-selector-zh-cn.html`.
Run `python3 scripts/brain.py validate` to check required fields, duplicate
names, detail paths, catalog alignment, and the offline page.
