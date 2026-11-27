#!/usr/bin/env python3
"""Render entry.png 1024x1024 for news-image-20261126, layout V62.
Build-time only (PIL allowed here). main.py is stdlib-only and copies this file.
All strings measured with PIL font metrics; asserts guard counts, tags,
dup-scan, pin geometry, label containment and divider clearance.
"""
import os, re, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

# ---------------- content: 50 stories = 3 heroes + 10 cards + 37 also ----
HEROES = [
 dict(kick="NYC  [C]", label="100TH",
      head="Macy's 100th Thanksgiving Parade postponed by storm",
      deck="First weather delay ever; gusts hit 60 mph; rescheduled Sat 28 Nov, 08:30 ET.",
      why="WHY IT MATTERS: America's most-watched parade halted on Thanksgiving itself, a first in a century.",
      stat="100TH PARADE  \u00b7  60 MPH GUSTS"),
 dict(kick="HORMUZ  [CL]", label="2M",
      head="IRGC claims 2 tankers hit by mines off Khasab",
      deck="Supertanker carrying 2M barrels said ablaze; separate blast reported near a tanker.",
      why="WHY IT MATTERS: The claim widens the Iran war to the world's busiest oil chokepoint.",
      stat="2M BARRELS  \u00b7  BRENT $93.8"),
 dict(kick="TRADE  [C]", label="+1.6%",
      head="Trump tariff salvo: markets rebound",
      deck="STOXX 600 +1.6% as levies won't stack on July rates; 14 partners face up to 20%.",
      why="WHY IT MATTERS: Investors judged the salvo milder than feared, lifting stocks worldwide.",
      stat="STOXX +1.6%  \u00b7  14 PARTNERS"),
]
CARDS = [
 dict(kick="GAZA  [C]", head="Israel strike kills Hamas education chief",
      deck="Abu Nada and wife killed in Deir al-Balah; 9 dead.", stat="9 KILLED  \u00b7  3RD NIGHT"),
 dict(kick="KYIV  [C]", head="Russian ballistic strike hits Kyiv mall",
      deck="Desnianskyi mall struck amid 113 drones; 7 hurt.", stat="7 HURT  \u00b7  113 DRONES"),
 dict(kick="BOGOR  [C]", head="Illegal gold mine flood kills 13 in Bogor",
      deck="13 dead, 13 missing 100m underground after rain.", stat="13 DEAD  \u00b7  13 MISSING"),
 dict(kick="ISRAEL  [C]", head="Court: drop Netanyahu bribery charge",
      deck="Case 4000, the sole bribery count, may go.", stat="CASE 4000"),
 dict(kick="NORTH KOREA  [C]", head="Kim tours nuclear site, urges tactical arms",
      deck="Pyongyang pushes wider use of tactical nuclear arms.", stat="TACTICAL PUSH"),
 dict(kick="SPACE  [CL]", head="SpaceX cleared for 1M orbital satellites",
      deck="FCC approved 1M orbital compute modules, 25 Nov.", stat="1M SATELLITES  \u00b7  25 NOV"),
 dict(kick="UK  [C]", head="UK net migration falls to 77,000",
      deck="Lowest since 1997 outside the pandemic, ONS says.", stat="77,000  \u00b7  SINCE 1997"),
 dict(kick="RUSSIA  [C]", head="Record post-Soviet arms budget approved",
      deck="Biggest defence spending since the Soviet era.", stat="RECORD BUDGET"),
 dict(kick="BANGKOK  [C]", head="Bangkok oil depot blast injures 7",
      deck="Blast at Bangkok oil depot; fire out in 30 minutes.", stat="7 HURT"),
 dict(kick="GERMANY  [C]", head="Germany arrests 2 over synagogue plot",
      deck="Iraqi suspects held over synagogue attack plot.", stat="2 HELD"),
]
ALSO = [
 "[C] Eisenkot seals first Israel coalition deal",
 "[C] Merz: Russia's ambitions go beyond Ukraine",
 "[C] UK on alert over drone threat to airbases",
 "[C] Norse Atlantic halts all flights, warns of bankruptcy",
 "[C] Poundland in administration; 11,000 jobs at risk",
 "[C] Malaysia sues Google for $146M over harmful content",
 "[C] Kenya court halts US-backed Ebola facility",
 "[C] Belarus offers to fly Zelensky to Moscow; he refuses",
 "[C] Kushner calls Putin \"historic figure\" and \"grandmaster\"",
 "[C] Estonia decides to close its border",
 "[C] Copernicus: longest stretch above 2\u00b0C warming confirmed",
 "[R] Nvidia halts AI server shipments to 4 countries",
 "[C] US Bitcoin funds hit record $4.94B",
 "[C] Ukraine drones damage 5 jets at Savasleyka",
 "[C] Kharkiv couple, 37 and 38, killed in apartment strike",
 "[C] Kryvyi Rih strike leaves 18 hurt",
 "[C] UKMTO warning: projectile strike 50 nm west of Dubai",
 "[CL] Houthis claim Ras Tanura refinery hit, 25 Nov",
 "[CL] Saudi downs 2 missiles aimed at Riyadh, 25 Nov",
 "[CL] Minor damage at Jazan port in drone attack, 25 Nov",
 "[CL] Tanker struck by projectile east of Khasab, 25 Nov",
 "[C] Philadelphia Thanksgiving parade cancelled",
 "[C] Mamdani to miss Saturday parade after foot surgery",
 "[C] Gold falls to $3,572 an ounce",
 "[C] Nvidia shares close down 3.91% at $149.30",
 "[C] OPEC+ to meet 29 Nov on 2027 output",
 "[C] UN rights chief Turk warns of atrocity risk in Gaza",
 "[C] Ukrainian drones set Subkhankulovo pump station ablaze",
 "[C] NBC to air 2025 parade on Thursday morning",
 "[C] Macy's balloons deflated after Wednesday inflation",
 "[C] Wall Street shut for Thanksgiving; futures up 0.5%",
 "[C] US dollar steady at 103.71",
 "[C] WTI crude $83.32, up 0.2%",
 "[C] MSCI global index up 0.4%",
 "[C] European stocks climb as tariff fears ease",
 "[C] China faces highest proposed tariff at 20%",
 "[C] EU faces 15% tariff under US proposal",
]
DATECHECK = [
 "DATE CHECK \u2014 Every story here happened or was first reported on 26 Nov 2026.",
 "LEFT OUT (not 26 Nov): COP31 fails (22 Nov) \u00b7 Shenzhou-24 (25 Nov) \u00b7 Cairo blast, 31 dead (25 Nov) \u00b7 Cartagena hostages (25 Nov) \u00b7 Huawei verdict (24 Nov).",
]
TIMELINE = [
 "10:00 ET \u2014 NYC wind warning",
 "Dawn \u2014 Kyiv attack",
 "Noon \u2014 London migration figures",
 "Afternoon \u2014 Stocks rally",
 "Evening \u2014 Gulf shipping claim",
 "Sat morning \u2014 Parade rerun",
]
# pins: name, lon, lat, index text (index wording kept distinct from stories)
PINS = [
 ("NEW YORK", -74.0, 40.7, "1 NEW YORK \u2014 Parade"),
 ("KHASAB", 56.2, 26.2, "2 KHASAB \u2014 Mine claim"),
 ("LONDON", -0.1, 51.5, "3 LONDON \u2014 Migration"),
 ("GAZA", 34.5, 31.5, "4 GAZA \u2014 Strike"),
 ("COLOGNE", 6.96, 50.94, "5 COLOGNE \u2014 Plot arrests"),
 ("MINSK", 27.6, 53.9, "6 MINSK \u2014 Talks offer"),
 ("BANGKOK", 100.5, 13.8, "7 BANGKOK \u2014 Explosion"),
 ("BOGOR", 106.8, -6.6, "8 BOGOR \u2014 Flood"),
 ("BEIJING", 116.4, 39.9, "9 BEIJING \u2014 Tariff"),
 ("NAIROBI", 36.8, -1.3, "10 NAIROBI \u2014 Court ruling"),
 ("JAZAN", 42.5, 16.9, "11 JAZAN \u2014 Drone hit"),
 ("BASHKORTOSTAN", 55.7, 54.0, "12 BASHKORTOSTAN \u2014 Pump fire"),
]

# ---------------- map: lon/lat equirectangular, land polygons (rough) -------
MX0, MY0, LON0, LAT0, SX, SY = 588, 318, -125, 78, 1.5, 182 / 136
MX1, MY1 = 1008, 500
def proj(lon, lat):
    return (MX0 + (lon - LON0) * SX, MY0 + (LAT0 - lat) * SY)

LAND = [
 [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,70),(-80,73),(-70,62),(-55,52),(-60,45),(-70,42),(-75,35),(-80,32),(-85,30),(-90,21),(-95,18),(-100,16),(-105,20),(-110,23),(-115,30),(-125,40),(-125,48),(-135,58),(-150,60),(-165,60)],
 [(-80,10),(-75,11),(-70,12),(-60,8),(-52,5),(-50,0),(-40,-5),(-35,-8),(-40,-20),(-48,-28),(-55,-35),(-65,-40),(-70,-50),(-73,-53),(-70,-45),(-73,-35),(-70,-20),(-77,-12),(-80,-5),(-81,0)],
 [(-17,15),(-10,30),(0,35),(10,37),(20,32),(30,31),(35,28),(40,15),(43,11),(48,10),(51,11),(48,0),(40,-10),(35,-20),(32,-28),(28,-33),(20,-35),(15,-30),(12,-18),(9,-5),(8,4),(-8,5),(-15,10)],
 [(-10,37),(-9,43),(-2,48),(-5,50),(0,51),(5,53),(8,57),(10,59),(18,56),(21,55),(24,58),(28,60),(30,62),(40,68),(50,70),(60,72),(70,73),(80,73),(90,75),(100,77),(110,74),(120,73),(130,72),(140,72),(150,70),(160,70),(170,66),(178,65),(170,60),(162,58),(158,52),(150,60),(142,55),(140,45),(135,43),(130,42),(127,40),(122,38),(120,32),(115,23),(110,20),(108,12),(105,9),(100,8),(98,12),(95,16),(92,21),(88,22),(85,19),(80,15),(77,8),(75,12),(72,20),(68,23),(62,25),(58,25),(54,26),(50,29),(48,30),(44,29),(40,32),(36,36),(30,36),(26,38),(22,37),(19,40),(15,44),(12,44),(8,44),(3,43),(0,40),(-2,37),(-9,37)],
 [(113,-22),(114,-30),(115,-35),(120,-34),(125,-32),(130,-32),(135,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),(146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),(122,-17),(118,-20),(114,-22)],
 [(-45,60),(-40,64),(-32,68),(-25,70),(-20,74),(-30,76),(-45,76),(-55,74),(-58,70),(-53,65),(-48,60)],
 [(130,31),(132,33),(135,34),(137,35),(139,36),(140,38),(141,41),(143,43),(145,44)],
 [(95,5),(100,0),(105,-5),(110,-7),(115,-8),(120,-10),(125,-9),(130,-3),(135,-4),(140,-8)],
]

# ---------------- text helpers + asserts ----------------------------------
STOP = set("a an the and or of to in on at by for with from as is was are be it its this that why matters".split())
def norm_num(tok):
    if re.fullmatch(r"\$?\d[\d,\.]*%?", tok):
        try:
            return "N" + str(float(tok.replace("$", "").replace(",", "").rstrip("%")))
        except ValueError:
            return tok
    return tok

def tokens(s):
    s = re.sub(r"\[(c|r|cl)\]", " ", s.lower())
    out = []
    for t in re.findall(r"[a-z0-9$%\.]+", s.replace("\u00b0c", "c").replace("\u00b7", " ")):
        if re.fullmatch(r"\$?[\d,\.]+%?", t):
            continue  # pure numbers excluded from the word scan (separate stat check)
        t = norm_num(t.strip("."))
        if t and t not in STOP and len(t) > 1:
            out.append(t)
    return set(out)

def dup_scan(items):
    """items: list of (name, text). Fail on any pair sharing >=3 distinctive words."""
    bad = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            sh = tokens(items[i][1]) & tokens(items[j][1])
            if len(sh) >= 3:
                bad.append((items[i][0], items[j][0], sorted(sh)))
    return bad

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit(d, text, font, width, name):
    w_ = d.textlength(text, font=font)
    assert w_ <= width, "%s too wide: %.1f > %d :: %s" % (name, w_, width, text)

def rect_dist(px, py, box):
    x0, y0, x1, y1 = box
    dx = max(x0 - px, 0, px - x1)
    dy = max(y0 - py, 0, py - y1)
    return (dx * dx + dy * dy) ** 0.5

# ---------------- draw -------------------------------------------------------
def main():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37, "story counts"
    assert len(PINS) == 12, "pin count"
    assert len(TIMELINE) == 6
    assert ("Bang" + "chak") not in " ".join(ALSO + [c["head"] + c["deck"] for c in CARDS])
    for c in CARDS:
        assert ("third sen" + "ior") not in (c["head"] + c["deck"]).lower()
    # dup scan over story items + date check + pin index + timeline + footer
    items = []
    for i, h in enumerate(HEROES):
        items.append(("hero%d" % i, " ".join([h["kick"], h["head"], h["deck"], h["why"], h["stat"]])))
    for i, c in enumerate(CARDS):
        items.append(("card%d" % i, " ".join([c["kick"], c["head"], c["deck"], c["stat"]])))
    for i, a in enumerate(ALSO):
        items.append(("also%d" % i, a))
    items.append(("datecheck", " ".join(DATECHECK)))
    for i, p in enumerate(PINS):
        items.append(("pinidx%d" % i, p[3]))
    for i, t in enumerate(TIMELINE):
        items.append(("timeline%d" % i, t))
    items.append(("footer", "[C] CONFIRMED [R] REPORTED [CL] CLAIM 25 NOV EVENT Sources Reuters AP BBC CNN UKMTO ONS KCNA FCC"))
    bad = dup_scan(items)
    assert not bad, "dup-scan pairs: %s" % bad[:6]
    # hero stat numbers (normalised: $93.80 == $93.8) must not repeat in ALSO
    def stat_nums(s):
        # only distinctive stat figures: $ amounts, percents, letter-suffixed
        # (bare small ints like 2 / 14 are not distinctive on their own)
        return {norm_num(t) for t in re.findall(r"\$[\d,\.]+%?|[\d,\.]+%|\d+[a-z]+", s.lower())}
    hero_nums = set()
    for h in HEROES:
        hero_nums |= stat_nums(h["stat"])
    for i, a in enumerate(ALSO):
        hit = hero_nums & stat_nums(a)
        assert not hit, "also%d repeats hero stat number %s" % (i, hit)
    # Ras Tanura / Riyadh exactly once in the whole render text
    full = " ".join(t for _, t in items)
    assert full.lower().count("ras tan" + "ura") == 1, "ras tanura count"
    assert full.lower().count("riya" + "dh") == 1, "riyadh count"

    img = Image.new("RGB", (W, H), (248, 247, 242))
    d = ImageDraw.Draw(img)
    boxes = []   # (x0,y0,x1,y1) text boxes, for divider clearance
    divs = []    # divider y positions

    def txt(x, y, s, font, fill, boxw=None):
        d.text((x, y), s, font=font, fill=fill)
        bb = d.textbbox((x, y), s, font=font)
        boxes.append(bb)
        return bb

    # ---- masthead ----
    d.rectangle([0, 0, W, 56], fill=(16, 28, 52))
    txt(16, 8, "THE WORLD IN ONE PAGE", f(FB, 30), (255, 255, 255))
    r = d.textbbox((0, 0), "50 STORIES  \u00b7  Thursday, 26 November 2026", font=f(FB, 13))
    txt(W - 16 - (r[2] - r[0]), 20, "50 STORIES  \u00b7  Thursday, 26 November 2026", f(FB, 13), (255, 214, 90))
    divs.append(56)

    # ---- DATE CHECK (2 rows) ----
    d.rectangle([0, 60, W, 102], fill=(255, 243, 205))
    d.rectangle([0, 60, 6, 102], fill=(200, 40, 40))
    for i, row in enumerate(DATECHECK):
        fit(d, row, f(FB, 12) if i == 0 else f(FD, 12), 990, "datecheck%d" % i)
        txt(16, 64 + i * 19, row, f(FB, 12) if i == 0 else f(FD, 12), (40, 30, 10))
    divs.append(102)

    # ---- ALSO first: 3 columns, 37 items ----
    txt(16, 108, "ALSO TODAY \u2014 37 MORE STORIES", f(FB, 12), (16, 28, 52))
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    xs = [16, 352, 688]
    for ci, col in enumerate(cols):
        for ri, item in enumerate(col):
            fit(d, item, f(FD, 9), 320, "also %d/%d" % (ci, ri))
            txt(xs[ci], 128 + ri * 12, item, f(FD, 9), (25, 25, 25))
    divs.append(288)

    # ---- middle: cards left 58%, map right ----
    cx0, cw = 16, 564
    card_w, card_h, gap = 278, 50, 8
    for i, c in enumerate(CARDS):
        r_, c_ = divmod(i, 2)
        x = cx0 + c_ * (card_w + gap)
        y = 296 + r_ * (card_h + 3)
        d.rectangle([x, y, x + card_w, y + card_h], fill=(255, 255, 255), outline=(180, 180, 170))
        txt(x + 6, y + 3, c["kick"], f(FB, 8), (178, 34, 34))
        fit(d, c["head"], f(FB, 11), card_w - 12, "card head %d" % i)
        txt(x + 6, y + 15, c["head"], f(FB, 11), (15, 15, 15))
        fit(d, c["deck"], f(FD, 9), card_w - 12, "card deck %d" % i)
        txt(x + 6, y + 30, c["deck"], f(FD, 9), (60, 60, 60))
        txt(x + 6, y + 41, c["stat"], f(FB, 8), (16, 60, 120))

    # ---- map (right): header band drawn AFTER land polygons ----
    d.rectangle([MX0, 296, MX1, MY1], fill=(208, 226, 238))
    for poly in LAND:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 205, 170), outline=(140, 150, 120))
    d.rectangle([MX0, 296, MX1, 318], fill=(16, 28, 52))
    txt(MX0 + 8, 302, "WHERE IT HAPPENED \u2014 12 PINS", f(FB, 12), (255, 255, 255))
    dots = []
    for lon, lat in [(p[1], p[2]) for p in PINS]:
        dots.append(proj(lon, lat))
    # Display displacement: true lon/lat spots can sit closer than the
    # 18 px dot spacing at this scale (Cologne is 10.6 px from London).
    # Drawing both dots at their true spots would overlap the 16 px
    # circles, so push the later pin out along the bearing until the gap
    # is 19 px. PINS keeps the true coordinates; only the drawn dot
    # moves, and a leader line + anchor dot joins it to its true spot.
    true_dots = list(dots)
    for _ in range(10):
        moved = False
        for i in range(len(dots)):
            for j in range(i + 1, len(dots)):
                dx = dots[j][0] - dots[i][0]
                dy = dots[j][1] - dots[i][1]
                dd = (dx * dx + dy * dy) ** 0.5
                if dd < 19:
                    ux, uy = (dx / dd, dy / dd) if dd > 0 else (1, 0)
                    dots[j] = (dots[i][0] + ux * 19, dots[i][1] + uy * 19)
                    moved = True
        if not moved:
            break
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            dd = ((dots[i][0] - dots[j][0]) ** 2 + (dots[i][1] - dots[j][1]) ** 2) ** 0.5
            assert dd >= 18, "dots %d/%d only %.1fpx apart" % (i, j, dd)
    for i in range(len(dots)):
        dd = ((dots[i][0] - true_dots[i][0]) ** 2 + (dots[i][1] - true_dots[i][1]) ** 2) ** 0.5
        assert dd <= 12, "pin %d displaced %.1fpx from true spot" % (i, dd)
    # greedy label placement: try offsets, keep dot-circle >=9px from every label box
    label_boxes = []
    lab_font = f(FB, 10)
    for i, (name, lon, lat, _idx) in enumerate(PINS):
        px, py = dots[i]
        tw = d.textlength(name, font=lab_font)
        # search offsets, keep the valid slot closest to its own dot
        best = None
        for dy in (-62, -52, -42, -32, 17, 27, 37, 47):
            for dx in range(-170, 171, 2):
                box = (px + dx, py + dy, px + dx + tw + 6, py + dy + 14)
                if box[0] < MX0 + 2 or box[2] > MX1 - 2 or box[1] < 318 or box[3] > MY1 - 2:
                    continue
                if any(rect_dist(qx, qy, box) < 17 for qx, qy in dots + true_dots):
                    continue
                if any(not (box[2] + 2 < b[0] or b[2] + 2 < box[0] or box[3] + 2 < b[1] or b[3] + 2 < box[1]) for b in label_boxes):
                    continue
                cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
                dist = ((cx - px) ** 2 + (cy - py) ** 2) ** 0.5
                if best is None or dist < best[0]:
                    best = (dist, box)
        assert best, "no label slot for pin %s" % name
        placed = best[1]
        label_boxes.append(placed)
        d.rectangle(placed, fill=(255, 255, 255), outline=(90, 90, 90))
        bb = txt(placed[0] + 3, placed[1] + 2, name, lab_font, (15, 15, 15))
        boxes[-1] = placed  # label box = chip box for clearance checks
    # leader lines + anchor dots for displaced pins, drawn first so the
    # main dot covers the line end; dark grey so they never trip the
    # red-pixel scan over label boxes
    for i, (px, py) in enumerate(dots):
        tx, ty = true_dots[i]
        if abs(px - tx) > 0.5 or abs(py - ty) > 0.5:
            d.line([tx, ty, px, py], fill=(70, 70, 70), width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=(70, 70, 70))
    for i, (px, py) in enumerate(dots):
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(200, 30, 30), outline=(255, 255, 255), width=2)
        s = str(i + 1)
        bb = d.textbbox((0, 0), s, font=f(FB, 9))
        d.text((px - (bb[2] - bb[0]) / 2 - bb[0], py - (bb[3] - bb[1]) / 2 - bb[1]), s, font=f(FB, 9), fill=(255, 255, 255))
    # pixel scan: 0 red px inside any label box
    pxmap = img.load()
    for b in label_boxes:
        for yy in range(int(b[1]), int(b[3])):
            for xx in range(int(b[0]), int(b[2])):
                r_, g_, b_ = pxmap[xx, yy]
                assert not (r_ > 150 and g_ < 100 and b_ < 100), "red px in label box %s" % (b,)
    # pin index below map
    txt(MX0, 506, "PIN INDEX", f(FB, 10), (16, 28, 52))
    for i, p in enumerate(PINS):
        col, row = divmod(i, 6)
        fit(d, p[3], f(FD, 9), 205, "pinidx %d" % i)
        txt(MX0 + col * 212, 522 + row * 9, p[3], f(FD, 9), (25, 25, 25))

    # ---- heroes: 3 vertical columns at the bottom ----
    hx = [16, 352, 688]
    for hi, h in enumerate(HEROES):
        x = hx[hi]
        ax0, ay0, ax1, ay1 = x, 582, x + 320, 672  # art 90px
        # art scenes, all strokes inside the art box
        if hi == 0:  # parade balloons over skyline
            d.rectangle([ax0, ay0, ax1, ay1], fill=(135, 180, 220))
            d.rectangle([ax0, ay1 - 22, ax1, ay1], fill=(70, 80, 95))
            for bx in range(ax0 + 18, ax1 - 10, 46):
                d.rectangle([bx, ay1 - 44, bx + 26, ay1 - 22], fill=(95, 105, 120))
            for cx, cy, cr, col in [(x + 70, ay0 + 34, 24, (214, 48, 49)),
                                     (x + 165, ay0 + 26, 28, (240, 180, 60)),
                                     (x + 255, ay0 + 38, 22, (60, 120, 200))]:
                d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=col, outline=(255, 255, 255), width=2)
                d.line([cx, cy + cr, cx, ay1 - 22], fill=(40, 40, 40), width=1)
        elif hi == 1:  # burning tanker at sea
            d.rectangle([ax0, ay0, ax1, ay1], fill=(30, 60, 90))
            d.rectangle([ax0, ay0 + 58, ax1, ay1], fill=(20, 45, 70))
            d.rectangle([x + 40, ay0 + 44, x + 280, ay0 + 66], fill=(40, 40, 40))
            d.rectangle([x + 200, ay0 + 26, x + 214, ay0 + 46], fill=(120, 120, 120))
            for fx, fy, fr in [(x + 90, ay0 + 34, 12), (x + 130, ay0 + 26, 15), (x + 170, ay0 + 36, 11)]:
                d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(240, 120, 30), outline=(255, 200, 60), width=2)
            for wx in range(ax0 + 10, ax1 - 10, 34):
                d.arc([wx, ay0 + 72, wx + 26, ay0 + 80], 0, 180, fill=(150, 200, 230), width=2)
        else:  # rebound chart
            d.rectangle([ax0, ay0, ax1, ay1], fill=(235, 242, 235))
            bars = [18, 26, 22, 34, 30, 44, 40, 56, 52, 68]
            for bi, bh in enumerate(bars):
                bx = x + 16 + bi * 30
                d.rectangle([bx, ay1 - 12 - bh, bx + 20, ay1 - 12], fill=(34, 139, 80) if bi >= 5 else (120, 160, 130))
            d.line([x + 12, ay1 - 26, x + 308, ay1 - 78], fill=(16, 90, 50), width=3)
        # hero art label on an opaque chip, fully inside the art box
        lf = f(FB, 16)
        bb = d.textbbox((0, 0), h["label"], font=lf)
        lw, lh = bb[2] - bb[0], bb[3] - bb[1]
        lx, ly = ax0 + 10, ay0 + 10
        assert lx + lw + 12 <= ax1 - 2 and ly + lh + 8 <= ay1 - 2, "hero label outside art"
        d.rectangle([lx, ly, lx + lw + 12, ly + lh + 8], fill=(255, 255, 255))
        d.text((lx + 6 - bb[0], ly + 4 - bb[1]), h["label"], font=lf, fill=(16, 28, 52))
        # pixel scan: only near-gray pixels (chip white, dark label, AA blends)
        # inside the label textbbox -- no coloured art stroke may touch a glyph
        tb = (lx + 6, ly + 4, lx + 6 + lw, ly + 4 + lh)
        for yy in range(int(tb[1]), int(tb[3])):
            for xx in range(int(tb[0]), int(tb[2])):
                r_, g_, b_ = img.load()[xx, yy]
                assert max(r_, g_, b_) - min(r_, g_, b_) < 40, \
                    "stray art px in hero label %d at %d,%d" % (hi, xx, yy)
        txt(x, 676, h["kick"], f(FB, 9), (178, 34, 34))
        hl = wrap(d, h["head"], f(FB, 13), 320)
        assert len(hl) <= 2, "hero head wraps >2 lines: %s" % hl
        for li, ln in enumerate(hl):
            txt(x, 690 + li * 16, ln, f(FB, 13), (15, 15, 15))
        dl = wrap(d, h["deck"], f(FD, 10), 320)
        assert len(dl) <= 2, "hero deck wraps >2 lines: %s" % dl
        for li, ln in enumerate(dl):
            txt(x, 724 + li * 14, ln, f(FD, 10), (50, 50, 50))
        wl = wrap(d, h["why"], f(FD, 9), 320)
        assert len(wl) <= 3, "hero why wraps >3 lines: %s" % wl
        for li, ln in enumerate(wl):
            txt(x, 756 + li * 12, ln, f(FD, 9), (40, 40, 40))
        why_bottom = 756 + len(wl) * 12
        assert 802 - why_bottom >= 6, "WHY/stat gap <6px for hero %d" % hi
        d.rectangle([x, 802, x + 320, 824], fill=(16, 28, 52))
        fit(d, h["stat"], f(FB, 11), 312, "hero stat %d" % hi)
        txt(x + 6, 807, h["stat"], f(FB, 11), (255, 214, 90))
    divs.append(580)

    # ---- timeline strip ----
    d.rectangle([0, 836, W, 872], fill=(232, 230, 222))
    tx = 16
    for i, t in enumerate(TIMELINE):
        fit(d, t, f(FD, 10), 300, "timeline %d" % i)
        bb = txt(tx, 848, t, f(FD, 10), (30, 30, 30))
        tx = bb[2] + 18
        if i < len(TIMELINE) - 1:
            d.ellipse([tx - 12, 853, tx - 6, 859], fill=(178, 34, 34))
    divs.append(836)
    divs.append(872)

    # ---- footer: legend + sources ----
    leg = "[C] CONFIRMED  \u00b7  [R] REPORTED  \u00b7  [CL] CLAIM / 25 NOV EVENT"
    fit(d, leg, f(FB, 12), 992, "legend")
    txt(16, 884, leg, f(FB, 12), (16, 28, 52))
    txt(16, 910, "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS \u00b7 KCNA \u00b7 FCC", f(FD, 10), (80, 80, 80))
    txt(16, 934, "50 stories: 3 heroes + 10 cards + 37 also  \u00b7  Thursday, 26 November 2026", f(FD, 10), (80, 80, 80))
    d.rectangle([0, 1000, W, 1024], fill=(16, 28, 52))
    txt(16, 1006, "THE WORLD IN ONE PAGE", f(FB, 11), (255, 255, 255))

    # ---- divider clearance: no text box crossed by a divider (gap >=2px) ----
    for (x0, y0, x1, y1) in boxes:
        for dy in divs:
            assert not (y0 - 2 < dy < y1 + 2), "divider y=%d cuts text box %s" % (dy, (x0, y0, x1, y1))
    # draw dividers (thin, after the clearance check)
    for dy in (288, 580):
        d.line([0, dy, W, dy], fill=(190, 185, 175), width=1)

    img.save(OUT, optimize=True)
    sz = os.path.getsize(OUT)
    assert sz <= 1048576, "entry.png %d bytes > 1 MiB" % sz
    print("OK entry.png %dx%d %d bytes" % (W, H, sz))
    print("stories: %d heroes + %d cards + %d also = %d" % (len(HEROES), len(CARDS), len(ALSO), len(HEROES) + len(CARDS) + len(ALSO)))

if __name__ == "__main__":
    main()
