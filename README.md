# Native Plants of Washington County, NY 🌲

An interactive visual guide to the **1,079 plant species native to Washington County, New York** (home of Shushan), grouped into nine browsable plant types: broadleaf trees, conifers, shrubs, wildflowers, grasses/sedges/rushes, ferns & allies, orchids, aquatic plants, and vines.

**[View the live guide →](https://tlogist.github.io/ecology-explorer/)**

## Features

- **Summary stats** — a header band showing 1,079 native species, 125 families, and 9 plant types at a glance
- **Browse by plant type** — category cards plus a sorted bar chart of how the flora breaks down; click a card *or* a chart bar to filter
- **Per-category guides** — selecting a plant type opens three panels: *Why it matters here* (local ecology), *In a Shushan garden* (zone 4b/5a growing notes), and *Spotlight species* (a few highlights with notes)
- **Active-filter chip** — the selected type shows as a removable chip, with a live count of matching species
- **Search** all species by common name, scientific name, or family (combines with the type filter)
- **Every species links** to its page on the New York Flora Atlas
- **Single self-contained `index.html`** — all markup, styles, data and logic inline; no build step, no dependencies

## Hosting on GitHub Pages

1. Push `index.html` and this README to a repository
2. In the repo: Settings → Pages → Source: "Deploy from a branch" → branch `main`, folder `/ (root)`
3. Your guide goes live at `https://tlogist.github.io/ecology-explorer/`

## Data

Species records come from a [New York Flora Atlas](https://newyork.plantatlas.usf.edu/) county search for plants native to Washington County (1,079 accepted names across 125 families). Plant-type groupings are assigned by family and genus and are approximate: they're meant for easy browsing, not formal taxonomy.

The data pipeline is included for reference: `plants_raw.json` is the scraped Atlas data, `classify.py` assigns each species to a plant type, `add_panels.py` injects the per-category guide panels into the page, and `plants_classified.json` is the intermediate result. None of these are needed to run the site — `index.html` is fully self-contained.

## License

Code: MIT. Species data © New York Flora Association, used with attribution.
