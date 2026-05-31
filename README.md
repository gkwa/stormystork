# stormystork

Calculate dough rise percentage.

## Usage

### Run from GitHub without a local clone

```bash
uvx --from git+https://github.com/gkwa/stormystork stormystork \
  --starting-volume=1100 \
  --side-reading=1700 \
  --dome-peak=2050
```

### Run with uv

```bash
uv run --no-active --project /Users/mtm/pdev/taylormonacelli/stormystork stormystork \
  --starting-volume=950 \
  --side-reading=1600 \
  --dome-peak=2500
```

### Run from project root

```bash
uv run --no-active stormystork --starting-volume=950 --side-reading=1600 --dome-peak=2500
```

### Generate a Google Sheets calculator

Emit a tab-separated block and copy it to the clipboard:

```bash
uv run --no-active stormystork --starting-volume=550 --side-reading=800 --dome-peak=1200 --format=tsv | pbcopy
```

In Google Sheets, select cell A1 and paste.

Inputs land in B1:B3 and everything else is a formula referencing them.

After the one-time paste, change the three inputs on your phone and the sheet recomputes.

No Python needed for daily use.
