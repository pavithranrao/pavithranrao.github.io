# Pavi's Garden

Personal website + blog at [pavithranrao.github.io](https://pavithranrao.github.io/).

Bare-bones HTML + CSS + a few lines of JavaScript. No site generator.

## Layout

```
index.html        home page (hero + writing list)
writing.html      all posts
about.html        about / links
404.html          not-found page
posts/            rendered posts (do not edit by hand)
notes/            post sources: markdown, plus raw HTML for interactive posts
assets/           style.css, pygments.css, site.js, favicon
build.py          renders notes/ -> posts/
```

## Writing a post

1. Add a markdown file to `notes/` (or a raw `.html` fragment for interactive posts).
2. Register it in the `POSTS` list in `build.py` (title, date, description).
3. Run `python3 build.py` (needs `markdown` and `pygments`, install with `pip install markdown pygments`).
4. Add it to the lists in `index.html` and `writing.html`.

## Deploying

The site is plain static files at the repo root, served by GitHub Pages.
`python3 build.py` output is committed, so deploys are just `git push`. No CI.
