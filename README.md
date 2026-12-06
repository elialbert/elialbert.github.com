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
