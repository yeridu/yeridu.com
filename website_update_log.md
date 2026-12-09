---
output:
  word_document:
    reference_docx: "C:/Users/yerid/Documents/reference_doc.docx"
---

**Website Update Log -- yeridu.com and mariomoralesgomez.com**

Purpose: a record of how the website is built and published, and of each update, so the next update can start from here instead of rediscovering the setup. Add a new dated entry at the bottom after every update.

**1. How the website is set up (verified 9 December 2026)**

- Source code: GitHub repository yeridu/yeridu.com, branch main. Local folder: C:\Users\yerid\Documents\01_Projects\personal_webpage.
- Site generator: Hugo Extended (version 0.154.4 on this computer) with the HugoBlox Academic theme. The theme modules are stored inside the repository in the folder _vendor, so no internet download is needed to build.
- Hosting: Cloudflare Pages, project name yeridu-com. Domains served by this project: yeridu.com, www.yeridu.com and yeridu-com.pages.dev.
- mariomoralesgomez.com and www.mariomoralesgomez.com do not host a copy of the site. Cloudflare sends every visitor there to the same page on https://yeridu.com/ (a permanent 301 redirect that keeps the path, for example mariomoralesgomez.com/cv/ opens yeridu.com/cv/). Publishing yeridu.com therefore updates both domains.
- Publishing is a direct upload from this computer with the Wrangler command-line tool. The Cloudflare Pages project is not connected to GitHub, so pushing to GitHub does NOT publish the site by itself. The file .github/workflows/deploy.yml (GitHub Pages) is not used.
- The GitHub repository yeridu/yeridu.github.io is a separate, older page and is not the website. The repository yeridu/yeridu is the GitHub profile page.

**2. The 25 MiB rule for large media**

- Cloudflare Pages refuses any single file larger than 25 MiB (26,214,400 bytes).
- Files larger than that live in the Cloudflare R2 storage bucket yeridu-media, under the same path they have on the site. Public address of the bucket: https://pub-0e740a91e7ed42799e8d8167de31184a.r2.dev
- Example: the site file /publication/morales-ipv-pregnancy-nvdrs-2026/video.mp4 is served from https://pub-0e740a91e7ed42799e8d8167de31184a.r2.dev/publication/morales-ipv-pregnancy-nvdrs-2026/video.mp4
- The script scripts/prepare_deploy.py handles this automatically after each build (see section 4). It finds the large files, checks that R2 already holds an identical-size copy (or uploads it when run with --upload), rewrites every link to point to R2, and removes the large copies from the upload folder.
- Large files are still kept in the GitHub repository (GitHub accepts files up to 100 MB), so the repository remains the complete source.

**3. Where each page lives (one page per menu heading since 9 December 2026)**

- Home: content/_index.md (photo, name, titles, short bio, social links). It also contains a small script that sends old one-page links such as yeridu.com/#publications to the new pages.
- Research: content/research/_index.md (Research Areas, then Methods and Tools).
- Publications: content/publications/_index.md (first-author cards with videos).
- Journey: content/journey/_index.md (Professional Journey timeline).
- Forthcoming: content/forthcoming/_index.md (Coming Soon, then National-Scale Analyses).
- Project: content/vision/_index.md (The Vision). The address is /vision/ because /project/ already holds media files.
- Blog: content/blog/_index.md.
- Contact: content/contact/_index.md.
- CV: content/cv/_index.md. This file is generated; do not edit it by hand (see section 4, step 2).
- Menu: hugo.toml, section [menu].
- Individual publication pages: content/publication/(name)/index.md, with their media files in the same folder or in static/publication/(name)/.

**4. Step-by-step: how to publish an update**

1. Edit the source file listed in section 3. Keep a copy of the original first.
2. If the CV changed: open a terminal in the personal_webpage folder and run
   python scripts/build_cv_page.py "C:/Users/yerid/Documents/OfficialDocs/CVs/(CV file name).docx"
   The script converts the Word CV into the website CV page. It leaves out the phone numbers by default; add --include-phone only if they should be public.
3. Preview locally: hugo server -D, then open http://localhost:1313 in the browser. Check every page you changed, at full width and at phone width.
4. Build the final site: move the old public folder out of the way (or delete it), then run hugo --minify. This creates the folder public.
5. Prepare the build for Cloudflare: python scripts/prepare_deploy.py --upload
   It must end with the line: public/ is ready: no file exceeds 25 MiB. If it stops with STOP, read the message; it names the file and the problem.
6. Publish: npx wrangler pages deploy public --project-name=yeridu-com --branch=main --commit-dirty=true
   If Wrangler says it is not logged in, run npx wrangler login first and approve the Cloudflare page that opens.
7. Check the live site: open https://yeridu.com and https://mariomoralesgomez.com and look at the pages you changed. The first request to a new page can show an old cached result for a few seconds after publishing; reload before concluding something is wrong.
8. Save the source to GitHub: git add (the changed files), git commit -m "short description", git push.

**5. Known issues not yet fixed (found 9 December 2026)**

- On the individual publication pages and on the tag and category list pages (47 links in total), the theme's PDF and Video buttons point to /paper.pdf and /video.mp4 at the root of the site, which do not exist. Cause: the publication front matter says url_pdf: "paper.pdf" (and similar), and the theme reads that as a root address. These links were already broken before 9 December 2026. A likely fix is to write the full path, for example url_pdf: "/publication/morales-depression-2023/paper.pdf", one publication at a time, then check each button.
- Text still saying "PhD Candidate": the author profile (content/authors/admin/_index.md, role field), the search-engine description in config/_default/params.toml, and the GitHub profile page (repository yeridu/yeridu).
- The Forthcoming page subtitle says "NTV South Africa"; the organization is the Nature's Valley Trust (NVT).
- The Belize card on the Forthcoming page is labelled In Progress, while the CV lists that paper as submitted to Violence Against Women.
- Room number: the Contact page uses A219BB as requested; the cover letter (Morales_CoverLetter_v6.docx) says A219B. One of the two should be confirmed.
- The AJPH research brief (Wallace et al., 2026) DOI 10.2105/AJPH.2026.308727 did not resolve at doi.org on 9 December 2026, so the Journey page links to the PubMed record (PMID 42784787). When the DOI works, the link can be switched.
- The Wrangler tool on this computer is version 4.58.0; version 4.172.1 is available. It worked for this update.

**6. Update history**

**9 December 2026 -- update from prompt_websiteupdate_v1.md (14 items)**

- Git branch website-update-2026-12, merged into main.
- Cloudflare Pages deployment f252d914 (https://f252d914.yeridu-com.pages.dev), production branch main.
- New R2 object: publication/morales-ipv-pregnancy-nvdrs-2026/video.mp4 (72,410,431 bytes), verified by size.
- New files: static/project/MarioMorales_Portrait.jpg; static/publication/morales-ipv-pregnancy-nvdrs-2026/video.mp4; static/publication/morales-bullying-opioid-2026/video.mp4 and poster.jpg; content/research, publications, journey, forthcoming, vision, blog and contact folders; scripts/build_cv_page.py; scripts/prepare_deploy.py; this log; website_update_report_v1.md.
- Changed files: content/_index.md, content/cv/_index.md, hugo.toml.
- Backup of the previous build (the version that was live before this update): C:\Users\yerid\AppData\Local\Temp\claude\s\073598648156\scratchpad\public_backup_20261209 (temporary folder; it may be cleared by Windows). The previous live version also remains available in Cloudflare as deployment 19bd2056 and can be restored from the Cloudflare dashboard (Workers and Pages, yeridu-com, Deployments, Rollback).
- Details of each item and how it was checked: website_update_report_v1.md.
