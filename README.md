# Binghamton University Finance Society website

Plain HTML site: 12 pages, no build step, no database. Open `index.html` in a browser to preview.

| File | Page |
|---|---|
| index.html | Home |
| about.html | About Us, Executive Board, past boards, FAQ |
| programs.html | Workshops and Recruiting Bootcamps |
| competitions.html | M&A, Equity Research, BRx and national competitions |
| placement.html | Placement |
| careers.html | Careers in Finance |
| investment-fund.html | Binghamton Investment Fund |
| brx.html | BRx |
| wif.html | Women in Finance |
| slides.html | Resources (slides and templates) |
| join.html / donate.html | Join Us / Support Us |

## Important before you start

Most photos, logos, slides and pitch files are still stored on the old Squarespace site
(bingfinance.org/s/...). If you cancel Squarespace or move the domain without copying them,
those links break. `make_self_contained.py` copies everything into an `assets` folder and
updates the links. Run it once, while Squarespace is still live (step 2).

## Going live with GitHub Pages (free)

1. **Unzip** this folder somewhere you can find it, for example your Desktop.
2. **Copy the images and files off Squarespace.** Install Python if you don't have it
   (python.org, or Anaconda). Open a terminal in this folder and run
   `python make_self_contained.py`. When it finishes, there is a new `assets` folder and
   every page points to it. Open `index.html` to check that photos still show.
3. **Make a GitHub account** at github.com. Use the club Gmail
   (bingfinancesociety@gmail.com) so the site isn't tied to one person.
4. **Create a repository.** Click **New**, name it `bingfinance-site`, set it to **Public**,
   and click **Create repository**.
5. **Upload the site.** On the new repository page, click **uploading an existing file**.
   Drag in everything inside this folder, including the `assets` folder. `index.html` must
   be at the top level, not inside another folder. Click **Commit changes**.
6. **Turn on GitHub Pages.** Go to **Settings > Pages**. Under *Build and deployment*,
   set Source to **Deploy from a branch**, Branch to **main**, folder **/ (root)**, then
   **Save**. After a minute or two the site is live at
   `https://<your-github-username>.github.io/bingfinance-site/`.
7. **Test everything** on that link: every menu item, the dropdowns, a few slide and pitch
   links, and the site on your phone.
8. **Point bingfinance.org at GitHub.**
   - In GitHub, **Settings > Pages > Custom domain**: enter `bingfinance.org` and save.
   - Where the domain is registered (likely Squarespace Domains), open DNS settings,
     remove Squarespace's website records, and add:
     - Four **A** records for `@`: `185.199.108.153`, `185.199.109.153`,
       `185.199.110.153`, `185.199.111.153`
     - One **CNAME** record for `www` pointing to `<your-github-username>.github.io`
   - DNS can take up to 24 to 48 hours. When the domain check passes in GitHub, tick
     **Enforce HTTPS**.
9. **Cancel the Squarespace website plan only after** bingfinance.org loads from GitHub and
   everything works. Keep the domain registration itself; don't let bingfinance.org expire.

## Updating the site later

- Small text edits: open the file on GitHub, click the pencil icon, edit, **Commit changes**.
  The live site updates in about a minute.
- New slides or pitches: upload the file into `assets/files`, then add a link to it in
  `slides.html` or `investment-fund.html`.
- New headshots: upload into `assets/img` and change that person's `src="..."` in the page.

## Easier alternative to GitHub

Netlify (netlify.com) or Cloudflare Pages: create a free account, drag this folder onto the
**Deploy** screen, and you get a live link right away. Custom domains work the same way:
follow their DNS instructions instead of step 8.
