"""
prepare_deploy.py -- get the built site (public/) ready for Cloudflare Pages.

WHY THIS SCRIPT EXISTS
    Cloudflare Pages refuses any single file larger than 25 MiB. The site's large
    videos and audio files therefore live in the Cloudflare R2 bucket "yeridu-media",
    under exactly the same path they have on the site, e.g.
        site:  /publication/morales-loneliness-2024/video.mp4
        R2:    https://pub-0e740a91e7ed42799e8d8167de31184a.r2.dev/publication/morales-loneliness-2024/video.mp4
    After every Hugo build, this script
      1. finds every file in public/ that is larger than 25 MiB,
      2. checks that the same file (same size) is already in R2,
      3. rewrites every link to it in the built pages so the browser fetches it from R2
         (absolute links like src=/publication/... AND relative ones like src=video.mp4),
      4. deletes the large copy from public/ so the Pages upload does not fail.
    If a large file is missing from R2 the script stops and prints the exact
    wrangler command to upload it (or uploads it for you with --upload).

USAGE (from the personal_webpage folder, after "hugo --minify")
    python scripts/prepare_deploy.py            # check, rewrite, delete
    python scripts/prepare_deploy.py --upload   # also upload missing files to R2
"""

import argparse
import os
import posixpath
import re
import subprocess
import sys
import urllib.request

LIMIT = 25 * 1024 * 1024                       # Cloudflare Pages per-file limit (25 MiB)
R2_BASE = "https://pub-0e740a91e7ed42799e8d8167de31184a.r2.dev"
BUCKET = "yeridu-media"
SITE_ORIGINS = ("https://yeridu.com", "https://www.yeridu.com", "https://mariomoralesgomez.com")

# An attribute that can point at a media file, in quoted or (minified) unquoted form.
ATTR = re.compile(r"""\b(src|href|poster|data-src)=("([^"]*)"|'([^']*)'|([^\s>"']+))""")


def r2_size(rel):
    """Return the size of the R2 copy in bytes, or None if it does not exist."""
    req = urllib.request.Request(f"{R2_BASE}/{rel}", method="HEAD",
                                 headers={"User-Agent": "yeridu-deploy-check"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return int(r.headers.get("Content-Length", "-1"))
    except Exception:
        return None


def page_url_dir(public, path):
    """URL directory of a built page: public/publication/x/index.html -> /publication/x/"""
    rel = os.path.relpath(path, public).replace(os.sep, "/")
    return "/" + posixpath.dirname(rel) + "/" if "/" in rel else "/"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--public", default="public")
    ap.add_argument("--upload", action="store_true", help="upload missing large files to R2 with wrangler")
    a = ap.parse_args()

    # 1. Large files -----------------------------------------------------------------
    big = {}
    for root, _, files in os.walk(a.public):
        for f in files:
            p = os.path.join(root, f)
            if os.path.getsize(p) > LIMIT:
                rel = os.path.relpath(p, a.public).replace(os.sep, "/")
                big[rel] = p
    print(f"{len(big)} files exceed 25 MiB")

    # 2. Are they in R2 with the same size? -------------------------------------------
    missing = []
    for rel, p in sorted(big.items()):
        local, remote = os.path.getsize(p), r2_size(rel)
        status = "OK" if remote == local else ("MISSING" if remote is None else f"SIZE MISMATCH (R2 {remote})")
        print(f"  {status:<12} {local:>11,} bytes  {rel}")
        if remote != local:
            missing.append(rel)
    if missing:
        for rel in missing:
            ctype = "video/mp4" if rel.endswith(".mp4") else ("audio/mp4" if rel.endswith(".m4a") else None)
            cmd = ["npx", "wrangler", "r2", "object", "put", f"{BUCKET}/{rel}", f"--file={big[rel]}", "--remote"]
            if ctype:
                cmd.append(f"--content-type={ctype}")
            if a.upload:
                print("uploading:", " ".join(cmd))
                subprocess.run(cmd, check=True, shell=(os.name == "nt"))
                if r2_size(rel) != os.path.getsize(big[rel]):
                    sys.exit(f"STOP: upload of {rel} could not be verified")
            else:
                print("  upload with:", " ".join(cmd))
        if not a.upload:
            sys.exit("STOP: upload the files above to R2 first (or rerun with --upload).")

    # 3. Rewrite links in every built text file ---------------------------------------
    targets = {"/" + rel for rel in big}
    changed_files, changed_links = 0, 0
    for root, _, files in os.walk(a.public):
        for f in files:
            if not f.endswith((".html", ".xml", ".json")):
                continue
            p = os.path.join(root, f)
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
            base = page_url_dir(a.public, p)
            count = 0

            def repl(m):
                nonlocal count
                value = m.group(3) if m.group(3) is not None else (m.group(4) if m.group(4) is not None else m.group(5))
                frag = ""
                for sep in ("#", "?"):
                    if sep in value:
                        value, rest = value.split(sep, 1)
                        frag = sep + rest + frag
                        break
                v = value
                for origin in SITE_ORIGINS:
                    if v.startswith(origin + "/"):
                        v = v[len(origin):]
                if v.startswith(("http://", "https://", "mailto:", "data:", "#")) or not v:
                    return m.group(0)
                resolved = posixpath.normpath(v if v.startswith("/") else posixpath.join(base, v))
                if resolved not in targets:
                    return m.group(0)
                count += 1
                return f'{m.group(1)}="{R2_BASE}{resolved}{frag}"'

            new = ATTR.sub(repl, text)
            # Plain-text mentions in feeds/search index (absolute URLs only).
            for t in targets:
                for origin in SITE_ORIGINS:
                    if origin + t in new:
                        count += new.count(origin + t)
                        new = new.replace(origin + t, R2_BASE + t)
            if count:
                with open(p, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
                changed_files += 1
                changed_links += count
    print(f"rewrote {changed_links} links in {changed_files} files")

    # 4. Remove the large copies so the Pages upload succeeds --------------------------
    for rel, p in big.items():
        os.remove(p)
    left = [os.path.join(r, f) for r, _, fs in os.walk(a.public) for f in fs
            if os.path.getsize(os.path.join(r, f)) > LIMIT]
    if left:
        sys.exit(f"STOP: still too large: {left}")
    print("public/ is ready: no file exceeds 25 MiB")


if __name__ == "__main__":
    main()
