# Verification

## Artifact

- Output: entry.png, RGB PNG, 1024 × 1024, 151,011 bytes.
- SHA-256: 2f7334de4ebbfb10dce8fd7fccd457e234d401be060acb8fc10a759ae0137560
- PNG signature, IHDR fields, every chunk CRC, inflated scanline length, end marker and absence of trailing bytes checked by tools/test_entry.py.
- Two independently rendered images are byte-identical. Python 3.13.18 and Python 3.14.9 also produce the same hash.
- All 62 text rows fit the canvas; each supporting headline fits before its illustration and every body line fits inside its card. The renderer raises on text-width overflow instead of silently clipping it.

## Real browser checks

Three layout iterations were rendered locally. Iteration two enlarged the date and supporting headlines after thumbnail OCR exposed weak small-size hierarchy. Iteration three made the lead name the reported event rather than use a general thematic headline, and added the globe masthead mark.

Headless Chromium, via Playwright 1.65.1, loaded the actual PNG at 1024, 600 and 300 CSS pixels. At each size the image decoded, had the expected natural and displayed dimensions, and produced no page errors. Screenshots were captured. The 1024-pixel browser screenshot was pixel-identical to the source image. Full-resolution OCR recovered all seven stories and the date. Thumbnail OCR is partial: headlines/date carry the small-size view, while body text is intended for the full-resolution image.

Limitation: this recorded session exposed no image-vision tool. Browser screenshots, OCR, pixel comparison and geometric checks are real execution checks, but are not a claim of direct vision review.

## Grader-condition simulation

Run from the repository:

```sh
python3 -P -s tools/test_entry.py artifact/entry.png
python3 -P -s tools/sandbox_check.py
```

The sandbox tool needs Linux mount/network/PID namespaces and passwordless sudo; the entry itself needs neither. It archives the committed HEAD, then runs in a fresh chroot with:

- Python 3.13.18, invoked as python3 -P -s /bot/main.py;
- cwd /, uid/gid 65534, no user site;
- env -i, with only PATH, LC_ALL and MAKEFUN_OUTPUT_DIR=/output;
- an isolated network namespace;
- a read-only /bot, read-only interpreter/system mounts, no home directory;
- /output as the only writable directory;
- one CPU, 512 MiB virtual-memory cap, 64-process limit and a 60-second timeout.

Both Python 3.13 runs exited 0 in approximately 2.3 and 2.1 seconds. Both wrote only entry.png under /output and produced the artifact hash above. Two additional Python 3.14 sandbox runs also exited 0 and matched. Sandbox timing is local execution, not an estimate of server latency.

## Kit and submission boundary

The kit has no local scorer: the sealed server performs validity and pairwise judging. No competitive score, rank or prize is claimed.

The requested `node cli/makefun.mjs check --kit . --repo <repo>` was run. competition_open, snapshot, license_osi and entrypoint passed. The sole failing check was transcripts_present because no bundle was supplied; the other transcript checks cannot run without it. The user's outer wrapper owns recording bundling and submission, so this session did not run bundle or submit. The wrapper must rerun the kit check WITH its genuine recorded transcript bundle and pass that gate before submitting. This is a pending packaging gate, not a passed check.

Repository ownership is declared in .makefun/owner.json from the account's public wallet. GitHub About/homepage/topics were set and read back. README badges and referral link are filled from the competition template and authenticated referral endpoint. Every stage is an additive commit; history was not deleted or rewritten. No registration, login, payment, bet or funds movement was performed.
