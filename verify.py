#!/usr/bin/env python3
"""Checks for the news-image-20261127 entry before submit.

  python3 verify.py

Checks (all must pass):
  1. entry.png exists, is 1024x1024 and <= 1 MiB.
  2. Stories are numbered 1..N in order, no gaps or doubles.
  3. Every story has a detail, a source and a badge; every drawn
     story (1-13) has a headline and a scene.
  4. Copy budgets (measured in characters, the same limits the
     layout was built for): lead headline <= 34, lead detail <= 96,
     WHY <= 95, card headline <= 37, card body <= 66, timeline
     label <= 16.
  5. Exactly 6 stories carry a stat (the six-figure strip); the
     masthead counts (stories shown, regions, fields) are sane.
  6. Map labels for stories 1-13 end up >= 16 px apart (same spiral
     placement as draw.py).
  7. No headline word is left unsupported by its detail (cheap
     cross-check: every number in a headline also appears in the
     detail or the banner).

Also writes check/preview300.png (300 px downscale) and crops of
the leads, one card, the map and the ALSO list for visual review.
"""

import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories as S
import draw as D

FAILURES = []


def check(name, ok, note=""):
    print(("PASS " if ok else "FAIL ") + name + (" -- " + note if note else ""))
    if not ok:
        FAILURES.append(name)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    png = os.path.join(here, "entry.png")
    check("entry.png exists", os.path.exists(png))
    if os.path.exists(png):
        im = Image.open(png)
        check("PNG is 1024x1024", im.size == (1024, 1024),
              "got %s" % (im.size,))
        size = os.path.getsize(png)
        check("PNG <= 1 MiB", size <= 1048576, "%d bytes" % size)
        check("PNG < 350 KB target", size < 350 * 1024, "%d bytes" % size)
        check("PNG format", im.format == "PNG")

    sts = S.STORIES
    check("numbering 1..N sequential",
          [s["n"] for s in sts] == list(range(1, len(sts) + 1)),
          "%d stories" % len(sts))
    for s in sts:
        base = "story %d" % s["n"]
        check(base + " has detail", bool(s.get("detail")))
        check(base + " has source", bool(s.get("source")))
        check(base + " has badge", s.get("badge") in D.BADGE_COLORS)
        check(base + " has region+field",
              bool(s.get("region")) and bool(s.get("field")))
        if s["n"] <= 13:
            check(base + " has headline", bool(s.get("headline")))
            check(base + " has scene", s.get("scene") in D.SCENES)

    # copy budgets
    for s in sts[:3]:
        check("lead %d headline <= 34 chars" % s["n"],
              len(s["headline"]) <= 34, "%d chars" % len(s["headline"]))
        check("lead %d detail <= 96 chars" % s["n"],
              len(s["detail"]) <= 96, "%d chars" % len(s["detail"]))
        check("lead %d why <= 95 chars" % s["n"],
              len(s.get("why", "")) <= 95, "%d chars" % len(s.get("why", "")))
    for s in sts[3:13]:
        check("card %d headline <= 37 chars" % s["n"],
              len(s["headline"]) <= 37, "%d chars" % len(s["headline"]))
        check("card %d body <= 66 chars" % s["n"],
              len(s["detail"]) <= 66, "%d chars" % len(s["detail"]))
    for t, lab in S.TIMELINE:
        check("timeline label <= 16 chars: %r" % lab, len(lab) <= 16,
              "%d chars" % len(lab))

    # stats / counts
    n_stats = sum(1 for s in sts if s.get("stat"))
    check("exactly 6 stats for the strip", n_stats == 6, "%d" % n_stats)
    regions = {s["region"] for s in sts}
    fields = {s["field"] for s in sts}
    check(">= 9 regions in data", len(regions) >= 9, "%d" % len(regions))
    check(">= 20 fields in data", len(fields) >= 20, "%d" % len(fields))
    check("DATE CHECK >= 15 items", len(S.DATE_CHECK) >= 15,
          "%d items" % len(S.DATE_CHECK))
    check("NOT_YET non-empty", len(S.NOT_YET) >= 3)

    # headline numbers must appear in detail or banner (cross-check)
    import re
    for s in sts[:13]:
        nums = re.findall(r"\d[\d,\.]*", s["headline"])
        for num in nums:
            ok = (num in s["detail"] or num in s.get("banner", "")
                  or num.replace(",", "") in s["detail"])
            check("story %d headline number %s supported" % (s["n"], num),
                  ok)

    # map label spacing: replay draw.py's spiral placement
    def px(lon, lat, box):
        x0, y0, x1, y1 = box
        return (x0 + (lon + 170) / 360.0 * (x1 - x0),
                y0 + (78 - lat) / 136.0 * (y1 - y0))

    box = (8, 719, 336, 876)
    placed = []
    min_d = 999.0
    for st in sts[:13]:
        cx, cy = px(st["lon"], st["lat"], box)
        bx, by = cx + 12, cy - 14
        for radius in range(11, 46, 3):
            done = False
            for ang in range(12):
                a = math.radians(ang * 30)
                tx = cx + math.cos(a) * radius
                ty = cy - 8 + math.sin(a) * radius
                if not (box[0] + 8 <= tx <= box[2] - 14
                        and box[1] + 4 <= ty <= box[3] - 14):
                    continue
                if all((tx - px2) ** 2 + (ty - py2) ** 2 >= 17 ** 2
                       for px2, py2 in placed):
                    bx, by = tx, ty
                    done = True
                    break
            if done:
                break
        for px2, py2 in placed:
            min_d = min(min_d, math.hypot(bx - px2, by - py2))
        placed.append((bx, by))
    check("map labels >= 16 px apart", min_d >= 16,
          "min %.1f px" % min_d)

    # visual review artefacts
    os.makedirs(os.path.join(here, "check"), exist_ok=True)
    if os.path.exists(png):
        im = Image.open(png)
        im.resize((300, 300), Image.LANCZOS).save(
            os.path.join(here, "check", "preview300.png"))
        im.crop((0, 160, 1024, 410)).save(
            os.path.join(here, "check", "crop_leads.png"))
        im.crop((0, 400, 520, 700)).save(
            os.path.join(here, "check", "crop_cards.png"))
        im.crop((0, 695, 340, 880)).save(
            os.path.join(here, "check", "crop_map.png"))
        im.crop((340, 695, 1024, 880)).save(
            os.path.join(here, "check", "crop_also.png"))
        print("wrote check/preview300.png + 4 crops")

    print()
    if FAILURES:
        print("FAILED: %d check(s): %s" % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
