# Deploying the site to GitHub Pages

There are three deployment paths. All of them publish the same static site;
none of them is required for the analysis itself.

## 1. `gh` (recommended)

```bash
readmenator . pages            # build docs/ first
readmenator . pages-gh --enable --watch
```

`pages-gh`:

1. writes `.github/workflows/pages.yml` (marked, idempotent, never overwrites
   a workflow you own);
2. adds `.nojekyll`, `robots.txt`, a styled `404.html`, `sitemap.xml`, and an
   optional `CNAME` to `docs/`;
3. enables or updates Pages through the API with GitHub Actions as the build
   source;
4. triggers the workflow and, with `--watch`, waits for the run.

Useful variants:

```bash
readmenator . pages-gh --dry-run                 # print commands, touch nothing
readmenator . pages-gh --domain docs.example.com
gh api repos/{owner}/{repo}/pages                 # inspect the Pages settings
gh run list --workflow pages.yml                  # see deployments
gh run watch                                     # follow the latest run
```

Requires `gh auth login` once. Without `gh`, the command explains the manual
path and exits without failing the build.

## 2. Docs branch (git only)

```bash
readmenator . pages
readmenator . doc-branch
```

This pushes the site to an orphan branch (`docs` by default) with `git push`
only. In the repository settings choose "Deploy from a branch" and point
GitHub Pages at that branch and root.

## 3. Actions workflow (committed site)

The generated `pages.yml` deploys `docs/` on every push to `main` using
`actions/configure-pages`, `actions/upload-pages-artifact`, and
`actions/deploy-pages`. Commit `docs/` (or build it in CI first) and push.

## Notes

- `.gitattributes` marks generated directories as `linguist-generated` so
  language statistics keep describing the source tree.
- The site is fully offline: no external fonts, scripts, or analytics.
- `docs/llms.txt` is the agent entry point; `docs/llms-full.txt` is the whole
  corpus in one budgeted file.
