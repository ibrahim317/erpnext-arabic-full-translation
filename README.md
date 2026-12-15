# Arabic Translations for Frappe / ERPNext / HRMS / Wiki

Complete Arabic translations for **Frappe Framework**, **ERPNext**, **HRMS** and **Frappe Wiki**, packaged as an installable Frappe app supporting **v15 and v16**.

## Coverage

Measured against the upstream `version-16` POT templates as of December 2026
(frappe v16.65.0, erpnext v16.63.0, hrms v16.60.2). HRMS's published
`version-16` POT was last regenerated in June 2026 and misses strings the code
already uses, so the HRMS row is measured against it merged with the `develop` POT:

| App | Translated | Untranslated | Fuzzy (excluded at runtime) |
|---|---|---|---|
| Frappe | 9,848 (100%) | 2 | 0 |
| ERPNext | 12,685 (100%) | 0 | 0 |
| HRMS | 2,989 (100%) | 0 | 0 |
| Wiki | 1,009 (99%) | 10 | 0 |

The open entries (`setup_wizard_text`, `title`) are dict keys that upstream passes
through `_()`, not text anyone sees. The v15 POTs (frappe v15.130.1, erpnext
v15.129.0, hrms v15.64.12) are covered too, except 134 Frappe icon names
(`align-left`, `chevron-up`, ...), which are glyph identifiers. The overlay catalog additionally
carries strings that upstream removed after v16 but that remain live on v15, site
labels no POT contains, and strings the current code already uses but the POTs have
not picked up yet (the Vue islands are not extracted at all) — 30,457 unique messages
in total. Wiki is measured against the strings extracted from frappe/wiki v3.7.0 (Wiki
publishes no POT); its 10 open entries are URLs, route examples and git terms
(`main`, `ours`, `theirs`) that stay as they are. Wiki ships in overlay mode only:
it has no Arabic catalog of its own to overwrite. Untranslated strings fall back to
English; nothing breaks.

## How it works

Frappe merges translations app by app **in installed order — later apps win**. This app ships a single merged catalog (`arabic_translations/locale/ar.po`); installed after `frappe`/`erpnext`/`hrms`, its strings override theirs without touching their source trees.

Two delivery modes, selected via `arabic_translations_mode` in `site_config.json`:

| Mode | What it does | Use when |
|---|---|---|
| `overlay` *(default)* | Compiles this app's own catalog. Other repos stay clean; survives `bench update`; works on Frappe Cloud. | Almost always |
| `overwrite` | Copies version-matched `ar.po`/`ar.csv` bundles into the other apps' trees (legacy behaviour), then force-compiles. Needs the bundle tarball from the GitHub Release — see [Overwrite mode](#overwrite-mode-bundles). | Docker images where assets are built from the patched files |
| `both` | Both of the above. | Belt and suspenders |

Version detection picks the newest bundle `<=` the running Frappe major version, so a future v17 still receives the v16 bundle instead of silently doing nothing.

### Version layout facts (verified against upstream release tags)

The usual summary — "CSV until v15, gettext from v16" — is right for ERPNext and
HRMS but not for the framework, which got the gettext backport mid-v15:

- **Frappe v15.0–v15.32** reads `frappe/translations/ar.csv`. **v15.33.0** backported
  gettext, so **v15.33+ and v16** read `frappe/locale/ar.po`. Verifiable per tag: the
  `v15.32.0` tree ships the CSV and has no `locale/ar.po`; `v15.33.0` ships the PO and
  has no `translations/ar.csv`. From v15.33 the loader reads CSV first and then the
  compiled MO, so **the MO overrides the CSV key by key** — a CSV-only package's
  framework translations are silently dead on any bench at v15.33 or later.
- **ERPNext / HRMS v15** are CSV throughout (`<app>/translations/ar.csv`); their **v16**
  branches use `<app>/locale/ar.po`. Neither got the backport.
- **The v15 Frappe bundle therefore ships both**: the CSV serves benches pinned below
  15.33 (which have no PO machinery at all), the PO serves 15.33+ (where the CSV alone
  would lose to Frappe's own MO). Both are generated from the same source catalog, so
  they cannot drift.

The bundles follow exactly that layout. They are **build output, not source** — generated from `locale/source/*.po` by `scripts/build.py` and attached to each GitHub Release rather than committed (they were three quarters of every diff, and only overwrite mode reads them).

## Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app https://github.com/ibrahim317/erpnext-arabic-full-translation
bench --site yoursite install-app arabic_translations
bench --site yoursite clear-cache
```

That's it for the default overlay mode. Translations are re-applied automatically:

- `after_install` — initial activation
- `after_app_install` — another app's install could ship its own `ar` catalog
- `after_migrate` — so `bench update` can't drop them
- `before_uninstall` — overwrite-mode files are git-restored; caches cleared

### Manual / CI application

```bash
# Apply for one site (respects arabic_translations_mode)
bench install-arabic-translations --site yoursite

# Force a mode for this run
bench install-arabic-translations --site yoursite --mode both

# Docker build (no site yet): copies bundles for every app in the environment
bench install-arabic-translations

# Undo overwrite mode (git-restores the touched files)
bench restore-original-translations --site yoursite
```

### Overwrite mode: bundles

Overlay mode needs nothing beyond the repository. Overwrite mode copies the
version-specific bundles into the other apps' trees, and those live in
`arabic_translations/locale/other-apps/`, which is **not committed**. Get them one
of two ways:

```bash
# a) the tarball attached to the matching GitHub Release (pin the tag you run)
REL=https://github.com/ibrahim317/erpnext-arabic-full-translation/releases
curl -fsSL "$REL/download/v0.4.0/arabic-bundles.tar.gz" \
  | tar -xz -C apps/arabic_translations/arabic_translations/locale/
#    or .../releases/latest/download/arabic-bundles.tar.gz to track the newest

# b) regenerate them yourself (needs gettext + babel, see Contributing)
python scripts/build.py . /path/to/pots
```

`bench install-arabic-translations` without `--site` (the Docker path) exits
non-zero with that instruction if the bundles are missing, so an image can't be
built silently untranslated.

### Docker

```dockerfile
RUN bench get-app https://github.com/ibrahim317/erpnext-arabic-full-translation --branch v0.4.0
RUN curl -fsSL https://github.com/ibrahim317/erpnext-arabic-full-translation/releases/download/v0.4.0/arabic-bundles.tar.gz \
      | tar -xz -C apps/arabic_translations/arabic_translations/locale/
RUN bench install-arabic-translations
RUN bench build
```

## Repository layout

```
arabic_translations/locale/
├── ar.po                      # merged overlay catalog (what overlay mode ships)
├── source/<app>/ar.po         # canonical per-app catalogs — edit these
└── other-apps/                # NOT committed: built by scripts/build.py, shipped as
    ├── v15/                   # arabic-bundles.tar.gz on each GitHub Release
    │   ├── frappe/frappe/locale/ar.po            # frappe >=15.33 (its own MO beats a CSV)
    │   ├── frappe/frappe/translations/ar.csv     # frappe <15.33 (no PO machinery yet)
    │   ├── erpnext/erpnext/translations/ar.csv   # erpnext v15 is CSV-only
    │   └── hrms/hrms/translations/ar.csv         # hrms v15 is CSV-only
    └── v16/<app>/<app>/locale/ar.po
scripts/
├── build.py            # repair + regenerate all bundles from source catalogs
├── build_overlay.py    # regenerate the merged overlay catalog
├── extract_todo.py     # regenerate the open-entries manifest for a translation pass
├── apply_trans.py      # apply a batch dict onto a source catalog (placeholder-guarded)
├── fill_from_upstream.py  # harvest safe entries from the upstream Crowdin exports
├── corrections.py      # hand-written fixes for placeholder-defective entries
└── check_catalogs.py   # CI gate: msgfmt, placeholder & artifact checks
```

## Contributing translations

Edit only `arabic_translations/locale/source/<app>/ar.po`, then regenerate:

```bash
pip install babel && sudo apt install gettext
python scripts/build.py . /path/to/pots       # rebuild v15+v16 bundles
python scripts/build_overlay.py arabic_translations/locale/source arabic_translations/locale/ar.po
python scripts/check_catalogs.py              # must pass before committing
```

Hard rules enforced by CI:

1. `msgfmt --check` must pass on every catalog.
2. A `msgstr` must never introduce a `{placeholder}` absent from its `msgid` — Frappe feeds `_()` output straight into `str.format()`, so extra placeholders raise `IndexError` → HTTP 500.
3. No HTML entity artifacts (`&#39;`, `&quot;`, …) in `msgstr`.
4. CSV bundles: no header row, no empty cells.

## License

MIT
