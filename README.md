# crumbleblog

Eli's blog at [elialbert.com](https://elialbert.com): a Hugo site served as Cloudflare Workers static assets, with Pagefind search and a Decap CMS at `/admin/`.

- `content/blog`, `content/tech-blog`, `content/bits`: posts (`YYYY-MM-DD-slug.md`)
- `layouts/`, `static/`: templates, CSS, JS, uploads (`static/assets/uploads`)
- `scripts/check-urls.py`: checks a list of URLs against `public/`

## Build and deploy

```sh
scripts/build.sh && npx -y wrangler deploy
```

`scripts/build.sh` runs `hugo --minify` and then `pagefind --site public`. Local preview: run `scripts/build.sh`, then serve `public/` (e.g. `python3 -m http.server -d public`). Search only works against a Pagefind-indexed build.

### Automatic deploys (Cloudflare Workers Builds)

Posts published from Decap only go live if a push to `master` triggers a build. Connect the repo in the Cloudflare dashboard: Workers & Pages → `crumbleblog` → Settings → Build → Connect to Git (`elialbert/elialbert.github.com`, branch `master`), with:

- Build command: `scripts/build.sh`
- Deploy command: `npx wrangler deploy`
- Build variable: `HUGO_VERSION=0.171.1` (the layouts need Hugo ≥ 0.146; `hugo.toml` enforces the minimum)
