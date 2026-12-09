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

**5. Known issues and open questions (updated 9 December 2026, second update)**

- The AJPH research brief (Wallace et al., 2026) DOI 10.2105/AJPH.2026.308727 did not resolve at doi.org on 9 December 2026, so the Journey page links to the PubMed record (PMID 42784787). When the DOI works, the link can be switched.
- CV.md (an old CV copy at the top of this repository, not used by the website) contains phone numbers and the repository yeridu/yeridu.com is public. Decision pending on whether to delete it.
- Spanish cover letter (Morales_CoverLetter_v6_ES.docx) still says room A219B; the confirmed room is A219BB. Decision pending.
- Presentation repositories that still say "PhD Candidate" because they record talks given before the PhD was completed: yeridu/jobmarket-presentation-2026 (README and slide page), yeridu/jobmarket-presentation-leiden-2026 (README), yeridu/THRIVE-Belize-GuestLecture (slide page). Left unchanged pending a decision.
- The Wrangler tool on this computer is version 4.58.0; version 4.172.1 is available. It worked for both updates on 9 December 2026.
- Fixed on 9 December 2026 (second update): the 47 broken PDF and Video buttons; all "PhD Candidate" text on the website; NTV changed to NVT; Belize card set to Submitted; room number confirmed as A219BB.

**5a. Rule for publication buttons**

- In content/publication/(name)/index.md, always write file addresses in full, starting with /publication/(name)/, for example url_pdf: "/publication/morales-depression-2023/paper.pdf". A short address such as "paper.pdf" or "video.mp4" makes the theme point the button to the root of the site, where the file does not exist.
- After a build, every internal link in public/ should point to a file that exists (the 9 December 2026 check counted 3,025 links and found 0 broken).

**5b. Checklist when the job title or status changes**

On 9 December 2026 the title appeared in each of these places:
- Website home page: content/_index.md (lines under the name).
- Author profile: content/authors/admin/_index.md (role field, About Me text, Current Focus section).
- Search-engine description: config/_default/params.toml (marketing.seo.description, under 160 characters).
- Contact page: content/contact/_index.md (availability sentence and location).
- CV page: regenerate from the Word CV with scripts/build_cv_page.py.
- Project notes: CLAUDE.md (User Preferences), SETUP_INSTRUCTIONS.md (example), webpage_content_guide.md, webpage_manual.md.
- GitHub profile page: repository yeridu/yeridu, file README.md (local folder C:\Users\yerid\Documents\01_Projects\yeridu-profile).
- Study repositories whose README states a paper's status (for example yeridu/nmpou, local folder C:\Users\yerid\Documents\01_Projects\nmpou\repo_build\nmpou). Pull before editing: on 9 December 2026 that local copy was 10 commits behind GitHub.
- Search method used: every tracked file in each local repository whose GitHub address contains yeridu, searched for "PhD Candidate", "Graduating May 2026" and "job market".

**6. Update history**

**9 December 2026 -- update from prompt_websiteupdate_v1.md (14 items)**

- Git branch website-update-2026-12, merged into main.
- Cloudflare Pages deployment f252d914 (https://f252d914.yeridu-com.pages.dev), production branch main.
- New R2 object: publication/morales-ipv-pregnancy-nvdrs-2026/video.mp4 (72,410,431 bytes), verified by size.
- New files: static/project/MarioMorales_Portrait.jpg; static/publication/morales-ipv-pregnancy-nvdrs-2026/video.mp4; static/publication/morales-bullying-opioid-2026/video.mp4 and poster.jpg; content/research, publications, journey, forthcoming, vision, blog and contact folders; scripts/build_cv_page.py; scripts/prepare_deploy.py; this log; website_update_report_v1.md.
- Changed files: content/_index.md, content/cv/_index.md, hugo.toml.
- Backup of the previous build (the version that was live before this update): C:\Users\yerid\AppData\Local\Temp\claude\s\073598648156\scratchpad\public_backup_20261209 (temporary folder; it may be cleared by Windows). The previous live version also remains available in Cloudflare as deployment 19bd2056 and can be restored from the Cloudflare dashboard (Workers and Pages, yeridu-com, Deployments, Rollback).
- Details of each item and how it was checked: website_update_report_v1.md.

**9 December 2026 -- second update (follow-up requests)**

- Cover letter: Morales_CoverLetter_v6.docx, room A219B corrected to A219BB (the only change in the document; the previous file is backed up in the session scratchpad folder coverletter_backup).
- Publication buttons: 7 front-matter lines in content/publication (six url_pdf lines and the diabetes video link) now use full addresses. Broken internal links: 47 before, 0 after. All 18 PDF, audio and video buttons on the six publication pages return 200 live.
- PhD Candidate removed: content/authors/admin/_index.md (role, About Me, Current Focus, expected-graduation line), config/_default/params.toml (SEO description), CV.md heading, SETUP_INSTRUCTIONS.md example, CLAUDE.md, webpage_content_guide.md and webpage_manual.md (both also received a read-first note about the new page layout). Live scan of all 114 pages: no "PhD Candidate", "Graduating May 2026" or "Expected graduation" remains.
- Forthcoming page: NTV South Africa changed to NVT South Africa; Belize card label changed from In Progress to Submitted.
- GitHub profile (yeridu/yeridu, commit 50b032c): headline Postdoctoral Researcher; Education lists Postdoctoral Research Associate I (2026-present) and PhD (2026); job-market sentence removed.
- nmpou repository (yeridu/nmpou, commit 969175b): README now states the article is published (Pediatrics Open Science 2(3):1-13, 2026; doi 10.1542/pedsos.2026-001614; PMID 42979259; PMCID PMC13730214), with APA and BibTeX for the published title, checked against PubMed and Crossref. Code and submitted abstract unchanged.
- CLAUDE.md: hosting corrected to Cloudflare Pages, publishing commands added, note that git push does not publish, and a rule to read this log before any website update.
- Cloudflare Pages deployment e6ca1c0b (https://e6ca1c0b.yeridu-com.pages.dev).

**9 December 2026 -- third update (THRIVE-Belize video on the Project page)**

- Added at the bottom of the Project page (content/vision/_index.md, live at yeridu.com/vision/): label "APHA 2026 - Poster flash talk", title "How AI Agents Helped Us Build the THRIVE-Belize Curriculum", authors line, the flash-talk video, a caption (length, narrator, AI-use statement, all taken from the APHA page) and a link to the poster, abstract and accessible handout at https://yeridu.github.io/THRIVE-Belize-APHA2026/.
- Files: static/project/thrive-belize-apha2026/flash-talk.mp4 (8,407,691 bytes, 4 min 35 s, byte-identical to video/THRIVE-Belize_APHA2026_flash-talk.mp4 in github.com/yeridu/THRIVE-Belize-APHA2026) and poster.jpg (title slide, 1280 x 720, made from that repository's video/poster_frame.png). The video is under 25 MiB, so it is served by Cloudflare Pages directly, not R2.
- Video size note: the theme limits every video to 400 pixels high, which adds black side bars to 16:9 videos in an 800-pixel column. This video's own style lifts that limit (max-height: none; aspect-ratio: 16 / 9). The other videos on the site were left as they were.
- Open item: the video has no captions file (WebVTT). Captions for recorded speech are an accessibility standard (WCAG 2.1, criterion 1.2.2); a transcript checked against the narration would be needed to add them.
- Cloudflare Pages deployment 898cf222 (https://898cf222.yeridu-com.pages.dev). Verified live on yeridu.com and through mariomoralesgomez.com.
- Revised the same day at Mario's request: the label, title, authors line, duration and the link to the APHA page were removed, because the video's title slide already shows them and the link led to the same video. The block now holds only the video and one caption line (narrator and AI-use statement). The title remains as the video's screen-reader label. Deployment e2bc0379.
- Design rule from this revision: do not repeat on the page what a video's title slide already shows, and do not link to another page that carries the same video.
