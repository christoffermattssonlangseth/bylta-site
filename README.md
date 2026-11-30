# bylta.app

The website for [Bylta](https://bylta.app): what should the kids wear to preschool today?

Static pages served by GitHub Pages: Swedish at the root, English in `en/`.

## Editing

The text lives in `tools/text_sv.py` and `tools/text_en.py`, and the page templates in `tools/build.py`. After editing, run:

```sh
python3 tools/build.py
```

and commit the generated HTML. Pushing to `main` publishes it (`.github/workflows/pages.yml`).

- `style.css`: the design (light/dark themes follow the system, with a toggle)
- `site.js`: theme toggle, reading progress, the snow/rain hero, and the "try it" model (a small port of the app's decision model)
- `images/`: screenshots from the iOS simulator with demo data, the app icon and `og.png` (the social card)
- `fonts/`: Libre Franklin and DM Sans, SIL Open Font License (`fonts/OFL.txt`)

Preview locally with `python3 -m http.server` and open http://localhost:8000.
