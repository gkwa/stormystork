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
uv run --project /Users/mtm/pdev/taylormonacelli/stormystork stormystork \
  --starting-volume=950 \
  --side-reading=1600 \
  --dome-peak=2500
```

### Run from project root

```bash
uv run stormystork --starting-volume=950 --side-reading=1600 --dome-peak=2500
```
