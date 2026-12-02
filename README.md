# akostajnel.com

My portfolio front page, served with GitHub Pages at [akostajnel.com](https://akostajnel.com/).

The work it shows lives in two other repos, served under the same domain:

| Repo | Served at | What it holds |
|---|---|---|
| [akos-tajnel-claude-assets](https://github.com/tajnelakos/akos-tajnel-claude-assets) | `akostajnel.com/akos-tajnel-claude-assets/` | The Seekridge work: Claude skills, design systems and the assets built with them |
| [pricehubble-work](https://github.com/tajnelakos/pricehubble-work) | `akostajnel.com/pricehubble-work/` | Real work from my role at PriceHubble |

## How the page is built

`index.html` is one self-contained file, built from `src/`:

- `src/work.py`: the project grid, one row per card, grouped by skill. PriceHubble cards (`tag="PriceHubble"`) sit next to the Seekridge ones for the same skill and get a "Real work at PriceHubble" label. `P` points to the Seekridge assets, `PH` to the PriceHubble work.
- `src/body.html`, `src/v2.css`: the page layout and styles.
- `src/shots/`: screenshots of the Seekridge assets, embedded in the page. PriceHubble shots are full URLs and load from the pricehubble-work repo, so no PriceHubble file lives here.

Rebuild after any change:

```bash
python src/build.py
```

Refresh the Seekridge screenshots from a checkout of the Seekridge repo:

```bash
SEEKRIDGE=../akos-tajnel-claude-assets python src/make-shots.py [shot names]
```

`launch-process/` is my product launch process as its own page (akostajnel.com/launch-process/), in the same look as the front page. The Seekridge repo keeps a Seekridge-branded version alongside the Claude skill.

`v2/` redirects the old /v2 address to the front page.
