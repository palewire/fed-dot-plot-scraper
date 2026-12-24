Extracting the ["dot plot"](https://en.wikipedia.org/wiki/Fedspeak#Other_usage) economic projections posted online by the [Federal Open Market Committee](https://en.wikipedia.org/wiki/Federal_Open_Market_Committee)

* [Source](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
* [Latest scraped data](https://github.com/palewire/fed-dot-plot-scraper/blob/main/data/dotplot.csv)

## Usage

Clone the repository.

```bash
gh repo clone palewire/fed-dot-plot-scraper
```

Move into the directory.

```bash
cd fed-dot-plot-scraper
```

Install the dependencies with [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Run the scraper.

```bash
uv run python -m src.scrape
```

That will output a CSV to the shell. You can write it to a file like this:

```bash
uv run python -m src.scrape > output.csv
```

## Contributing

Run `make bootstrap` to set up a checkout, `make check` for quick checks and `make verify` before opening a pull request. See [AGENTS.md](AGENTS.md) for the full guide.

The daily scrape in `.github/workflows/scrape.yaml` installs from `uv.lock`, the same lock file used for development.
