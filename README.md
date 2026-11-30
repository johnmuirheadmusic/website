# John Muirhead — website

The official site for John Muirhead, built around *The Nomad & The Never Ending Road*.
Five pages: Home (photo + tour dates), Tour, Music, Contact, Sign Up. Shop links out to the Shopify store.

A preview of this exact version is up at https://hqrecords.io/jmtest1/.

It's a plain static site: HTML, CSS and a little JavaScript, with no frameworks and nothing to install.
That means it can be hosted free on **GitHub Pages** and pointed at johnmuirhead.com.

---

## Getting it live (GitHub Pages + your domain)

If you're using Claude Code, just open this folder and ask it to "put this on GitHub Pages and connect johnmuirhead.com".
`CLAUDE.md` has everything it needs. Here's what that involves, if you'd rather do it by hand:

1. **Create a repository** on GitHub (e.g. `johnmuirhead-website`) and push this folder to it. It can be public or private; private repos need a paid GitHub plan to use Pages.
2. **Turn on Pages:** repo → Settings → Pages → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)` → Save.
3. **Add the domain:** same page → Custom domain → `johnmuirhead.com` → Save. Tick *Enforce HTTPS* once it's offered (can take up to an hour).
4. **Point the domain at GitHub** at wherever johnmuirhead.com is registered (currently the site runs on Squarespace):
   - `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` record for `www` → `<your-github-username>.github.io`
   - Remove the old Squarespace records for `@` and `www`.

   DNS changes can take a few hours to spread. The old Squarespace site keeps working until they do. **Don't cancel Squarespace until the new site is showing on johnmuirhead.com.**

---

## Making changes

The five `.html` pages are **generated**. Don't edit them directly. Edit these instead:

| What | Where |
| --- | --- |
| Page content, links, nav, embeds | `tools/build.py` |
| Look and layout (colours, sizes, spacing) | `style.css` |
| The tilting LP cards on Music | `tilt.js` |
| Images | `img/` |
| Platform icons (inlined at build time) | `icons/` |

Then rebuild the pages:

```bash
python3 tools/build.py .
```

Commit and push, and GitHub Pages updates the live site in about a minute.

After any change to `style.css`, bump `V='..'` near the top of `tools/build.py` so visitors' browsers fetch the new stylesheet instead of a cached one.

To preview locally: `python3 -m http.server 8000` in this folder, then open http://localhost:8000.

---

## Things that update themselves

- **Tour dates** come from Seated. Add or edit shows in Seated and the site updates; no code change needed.
- **Sign-up form** (Contact + Sign Up) is the Laylo drop embed. Its look is set by the `color` and `theme` values in the embed link in `tools/build.py`. If you re-copy the embed code from Laylo, swap the new link in there.
- **Shop** links to https://johnmuirhead.myshopify.com/collections/all.
- **Music** links to Spotify, Apple Music, YouTube, Amazon Music and Bandcamp. The three LP cards link to the vinyl product page.

## Credits & rights

- Brand system: *John Muirhead / The Nomad — Brand Guidelines V2*. Colours, logos and the paper-grit texture come from it.
- Album cover and home photo: from *The Nomad & The Never Ending Road* artwork.
- Live and backstage photos: Jada (camera roll set).
- Gas-station photo (Contact): from the Nomad shoot.
- Tour wordmark and road photo: *The Never Ending Road Tour* admat files.
- The flower cursor: the hand-drawn flower from the inside of the deluxe gatefold.
- Platform icons: Simple Icons (CC0).

Built by Enlightened Management. Questions: info@enlightenedmanagement.com
