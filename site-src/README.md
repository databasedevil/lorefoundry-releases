# Website source

The LoreFoundry website is served by GitHub Pages from `docs/` on `main`. `docs/` is
generated: edit the files here, then rebuild.

```
python3 site-src/build.py <app source>/LoreFoundry.Core/Help/HelpTopics.cs docs
```

- `build.py` holds the page text (overview, features, FAQ, screenshot captions) and the
  shared header and footer.
- The Help page is made from the app's own F1 help (`HelpTopics.cs`), so rebuild after the
  in-app help changes. Installation and troubleshooting topics are added in `build.py`.
- `style.css` and `site.js` are copied into `docs/` as they are; the banner, icon and social
  preview come from `assets/`.
- Screenshots live in `docs/screenshots/` under the names listed in `SHOTS` in `build.py`.
  A missing one shows as a labelled empty frame.
