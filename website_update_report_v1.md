---
output:
  word_document:
    reference_docx: "C:/Users/yerid/Documents/reference_doc.docx"
---

**Website Update Report v1 -- 9 December 2026**

Source of instructions: prompt_websiteupdate_v1.md (14 updates). Live sites: https://yeridu.com and https://mariomoralesgomez.com (the second redirects to the first, so both show the same pages). Cloudflare deployment f252d914. GitHub repository yeridu/yeridu.com, branch main.

**How verification was done for every item**

- Local check: the site was built with Hugo and opened in Chrome on a local preview server before publishing.
- Live check: after publishing, each page was downloaded from yeridu.com and searched for the new text (present) and the removed text (absent), and each changed page was opened in Chrome.
- Domains: yeridu.com, www.yeridu.com, mariomoralesgomez.com and www.mariomoralesgomez.com were each requested; the last two arrive at the matching yeridu.com page with status 200.
- Phone width: all nine pages were rendered at 390 pixels wide; no page was wider than the screen.
- Links: every internal link in the built site (3,025 links) was checked. No new broken link was introduced; 47 broken links that existed before this update are listed under Flags.

**Item 1 -- Photo above the name**

- Done: the sea image was replaced with MarioMorales.jpeg, cropped to a 600 x 600 square (static/project/MarioMorales_Portrait.jpg, 100 KB). Alt text: Portrait of Mario Morales - Photo credit: Personal collection.
- Why this photo: the face and eyes are fully visible, the portrait framing fits the circular frame, and it reads as professional. MarioMorales2.jpeg shows mirrored sunglasses and a helmet in a wide landscape frame, so the face would be small and partly hidden inside the circle.
- Verified: live home page shows the new photo (screenshots at desktop and phone width).

**Item 2 -- Titles under the name**

- Done: "PhD Candidate in Health Behavior and Health Promotion" was replaced with "Postdoctoral Research Associate I". Below it: "PhD in Health Behavior and Health Promotion" and "Certificate in Computational Social Science". The certificate row already existed, so it was kept rather than duplicated.
- Verified: each of the three lines appears once on the live home page.

**Item 3 -- Graduation announcement**

- Done: the box "Graduating May 2026 -- Open to postdoctoral and research positions" was deleted, including its "Get in touch" button.
- Verified: the text appears on no live page.

**Item 4 -- CV**

- Done: the CV page (yeridu.com/cv/) was regenerated from MarioMorales_CV_Full_120726.docx by a new script, scripts/build_cv_page.py, so future CV updates take one command (see website_update_log.md).
- Verified: the page text was compared with the Word file word by word (6,923 words in the Word file). The only differences are: (a) the name is written Mario Morales, PhD instead of all capitals; (b) the phone line is left out; (c) a "Back to Home" link at the bottom. All 12 CV sections appear in the original order.
- Note: the old web CV had a "Research Agenda Summary" and "Selected Key Achievements" section that is not in the new Word CV, so it is no longer on the page.
- Note: the phone numbers were left out on purpose (the previous web CV also had no phone). They can be added with the option --include-phone.
- Note: the Word CV lists the postdoctoral position under Chronology of Education as well as Employment; the page mirrors the Word file as written.

**Item 5 -- Research Areas order**

- Done: the order is now Violence Prevention, Substance Use, Mental Health, One Health.
- Verified: live yeridu.com/research/ shows the cards in that order.

**Item 6 -- English IPV video at the top of Publications**

- Done: a new first card, "Intimate Partner Violence in Pregnancy-Associated Violent Deaths in the US" (Violence Prevention; Manuscript in preparation; presented at APHA 2026), with the English explainer video from github.com/yeridu/IPV-Pregnancy-Associated-Deaths-NVDRS (file video/IPV_Methods_Explained_v4.mp4, 41 min 30 s). There is no link box to the paper, as requested.
- The video is 72 MB, above the 25 MiB limit of Cloudflare Pages, so it is served from Cloudflare R2.
- Verified: the local copy is byte-identical to the GitHub file (same Git checksum); the R2 copy has the same size (72,410,431 bytes); the live page loads the video with its full length.

**Item 7 -- 3-minute bullying and opioids video and podcast link**

- Done: a second card, "Self-Medicating Social Pain? Bullying, Suicidality, and Opioid-Specific Risk in US Adolescents" (Substance Use; Pediatrics Open Science, 2026), with the 3-minute video (2 min 59 s), a "Read Paper" button (https://doi.org/10.1542/pedsos.2026-001614) and a "Listen: Pediatrics On Call podcast interview" button (https://open.spotify.com/podcast-chapter/3y7vTvRrDRZl4m14fTh9NQ).
- Verified: the video is byte-identical to the file in github.com/yeridu/nmpou; the DOI opens the article; the Spotify link opens the Pediatrics On Call chapter "Understanding Substance Use Risks in US Adolescents"; the live page plays the video.
- Added without being asked: a still image of the video's title slide (poster.jpg), shown before playback, because the video's first frame is black.

**Item 8 -- Whale and Dolphin Tales replaced by the Nature's Valley study**

- Done: the card now reads "Research Proposal: Psychosocial Dimensions of Conservation in a UNESCO Biosphere Reserve: Perceived Ecological Condition, Stewardship, and Systems Mapping in Nature's Valley, South Africa", with the authors as listed in the document (Hendri Coetzee as project leader) and a short summary of the design taken from the document: mixed methods; Nature's Valley, Kurland and Covie; about 300 to 370 households; focus groups, interviews, participatory systems mapping and a governance network survey; associations only, because the survey is cross-sectional.
- Verified: live yeridu.com/forthcoming/ shows the new card; "Whale and Dolphin Tales" appears on no live page.

**Item 9 -- "My informants"**

- Done: changed to "My interlocutors".
- Basis: Leve, L. (2022). Interlocutors: Language, power and relationality in decolonial ethnographic practice. Fieldwork in Religion, 17(1). https://doi.org/10.1558/firn.22603 -- the abstract identifies "interlocutor" as one of the most common current replacements for "informant" in anthropology.
- Verified: live yeridu.com/journey/ contains "interlocutors" and no "informants".

**Item 10 -- New 2026-present entry in Professional Journey**

- Done: a new last entry, "2026-present -- AI and Violence Surveillance: Health Promotion Sciences, Tucson". The paragraph is drawn from Morales_CoverLetter_v6.docx (coding 400 pregnancy-associated violent death narratives with Dr. Maeve Wallace; at least one in five suicides with known circumstances related to intimate partner violence; a text classifier that runs only on local computers; the 2026 AJPH brief on nonfatal strangulation doubling from 2016 to 2025; 1,257 forensic nurse examiner records; F1 0.93 for firearms and 0.94 for knives).
- Links: "Read our AJPH research brief" opens the PubMed record https://pubmed.ncbi.nlm.nih.gov/42784787/ (Am J Public Health. 2026 Dec;116(12):1937-1940). "Colleague's related work" opens https://publichealth.arizona.edu/directory/maeve-wallace.
- Why PubMed and not the journal page: the article's DOI (10.2105/AJPH.2026.308727) was not yet registered at doi.org on 9 December 2026, and the journal site required a human-verification check that could not be passed automatically. The PubMed record is the public online version confirmed to exist. [FLAG: please confirm whether you prefer the journal link once the DOI works.]
- Verified: both links return the expected pages; the entry is the last one on the live page.

**Item 11 -- National-Scale Analyses**

- Done: only "Physical Domestic Violence Justification in Belize (MICS5)" remains; the bullying/opioid and IPV/NVDRS cards were removed (both studies now appear on the Publications page).
- Verified: live yeridu.com/forthcoming/ contains the Belize card and neither removed card.

**Item 12 -- "Actively seeking" sentence**

- Done: deleted. The Contact page now opens with "Open to collaboration, speaking invitations, and job opportunities."
- Verified: the sentence appears on no live page.

**Item 13 -- Location**

- Done: Health Promotion Sciences Department A219BB / Mel and Enid Zuckerman College of Public Health / University of Arizona, Tucson, AZ (three lines).
- Verified: live yeridu.com/contact/.
- [FLAG: the room number is A219BB as you wrote it; the cover letter says A219B. Please confirm which is correct.]

**Item 14 -- One page per menu heading**

- Done: the single long home page was split into eight pages, and each menu item now opens its own page: Home (/), Research (/research/), Publications (/publications/), Journey (/journey/), Forthcoming (/forthcoming/), Project (/vision/), Blog (/blog/), Contact (/contact/). The sections were moved without changing their text, apart from the edits in items 1 to 13.
- The Project page lives at /vision/ because the address /project/ already holds media files.
- Old links (for example yeridu.com/#publications, which may appear on posters, slides or e-mails) still work: they now open the matching new page.
- Verified: each page shows only its own sections, the menu highlights the current page, and old links redirect (tested live).

**Changes made without an explicit request (please review)**

- A small script on the home page that forwards old one-page links (yeridu.com/#section) to the new pages, so existing links are not broken by item 14.
- The poster image for the 3-minute video (item 7).
- Two scripts for future updates: scripts/build_cv_page.py (item 4) and scripts/prepare_deploy.py (moves files over 25 MiB to R2 when publishing).
- Side effect of prepare_deploy.py: some individual publication pages (for example /publication/morales-depression-2023/) linked their large videos and audio with a short relative address that had never been switched to R2, so those players returned "not found" on the live site before this update. The script now switches them too, and they play.

**Flags -- found but not changed**

- 47 links on individual publication pages and tag/category pages point to /paper.pdf or /video.mp4 at the root of the site and do not work. They were already broken before this update (same 47 in the previous build). A fix is described in website_update_log.md, section 5.
- "PhD Candidate" still appears in the author profile (content/authors/admin/_index.md), in the search-engine description (config/_default/params.toml) and on the GitHub profile page (repository yeridu/yeridu, which also says "Graduating May 2026").
- The Forthcoming page subtitle says "NTV South Africa"; the organization is the Nature's Valley Trust (NVT).
- The Belize card says In Progress; the CV lists the paper as submitted to Violence Against Women.
- The github.com/yeridu/nmpou README still describes the paper as under review; it is now published.
- The repository yeridu/yeridu.github.io was not changed: it is an older separate page, not the website.

**Outputs**

- Live: https://yeridu.com and https://mariomoralesgomez.com (deployment f252d914).
- GitHub: yeridu/yeridu.com, branch main (all source changes, the two scripts, this report and the log).
- Log for the next update: website_update_log.md.
