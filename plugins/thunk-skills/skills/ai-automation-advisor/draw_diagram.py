#!/usr/bin/env python3
"""Draw a Thunk.AI-style diagram as a self-contained SVG, from a JSON spec or a built-in concept.

    python3 draw_diagram.py spec.json -o out.svg      a personalized diagram from your spec
    python3 draw_diagram.py --concept token-os -o out.svg
    python3 draw_diagram.py --list                     the concepts and the spec kinds

Standard library only. The SVG needs no fonts or files beside it: it names the Brygada 1918
serif and falls back to Georgia. All text is escaped, so any text from a conversation is safe.

Spec kinds (the "kind" field) and their fields:

  flow       How work flows today (or will flow). lanes: [{id, label}]; steps: [{id, lane,
             label, note?, mark?, col?}] in order (col defaults to the step's position; give two
             steps the same col to stack them); links: [{from, to, label?}]. mark is one of
             pain, ai, human, system, wait.
  matrix     A 2x2 of options or opportunities. x: {label, low, high}; y: {label, low, high};
             quadrants: [top-left, top-right, bottom-left, bottom-right] names; items: [{label,
             x, y, note?}] with x and y from 1 to 5. Items are numbered, with a key beside.
  blueprint  What we would build: one thunk. workItem; channels: [..]; steps: [{label, kind,
             does?, when?, or?, and?, rejected?, ends?, uses?: [connection]}] with kind ai,
             review, approval or human; when ("the request names salary") marks a step that
             runs only for some work items: it is drawn dashed, with "Only when ..." on it.
             or: true makes a step an alternative to the one before it, and and: true makes it
             run at the same time: they share a column, headed "One of these" or "All of
             these". Among alternatives at most one has no when; it reads "Otherwise".
             rejected ("Returned to the requester with the reason") draws the path out of a
             step where a person or a rule can say no; ends ("Held for the branch") marks a
             step after which a work item goes no further: it says so in the step, and the
             arrow to the next step comes from the step before it;
             connections: [..]; state: [..] (the properties each work item holds); people:
             [{role, does}]; outputs?: [..].
  compare    Old way and new way. left/right: {title, items: [..], emphasis?}; the right column is
             the new way; emphasis is the index of the one item drawn in blue. note?: a line
             under both columns.
  layers     A stack of layers, top to bottom. layers: [{label, items: [..], highlight?}];
             side?: {label, items: [..]} drawn as a column at the right of the stack.
  roadmap    Phases left to right. phases: [{label, duration?, items: [..]}].

Every spec also takes title and subtitle. Keep labels short: text that does not fit its box is
cut with an ellipsis and named in a warning on standard error; shorten it and draw again.
A flow of more than seven columns gets a warning too: put steps that happen at the same
time in one column, or move detail to the blueprint.
"""
import argparse
import json
import math
import re
import sys
from xml.sax.saxutils import escape as _xml_escape

# Thunk.AI presentation design system tokens (cornfield).
C = {
    "ground": "#F6EBD4", "ink": "#403011", "olive": "#626C3B", "moss": "#83792E",
    "goldenrod": "#E8AF3B", "copper": "#CC914D", "walnut": "#8D6348", "parchment": "#EFE0C2",
    "blue": "#204C8E", "white": "#FFFDF7",
}
FONT = "'Brygada 1918', Georgia, 'Times New Roman', serif"
MARKS = {  # fill, text colour, legend label
    "ai": (C["olive"], C["ground"], "AI agent step"),
    "human": (C["goldenrod"], C["ink"], "Person"),
    "system": (C["parchment"], C["ink"], "Business system"),
    "pain": (C["copper"], C["ink"], "Pain point"),
    "wait": (C["white"], C["ink"], "Waiting / hand-off"),
    None: (C["ground"], C["ink"], None),  # unmarked: plain, so it is not read as a wait
}
STEP_KINDS = {  # blueprint step kind -> fill, text, label
    "ai": (C["olive"], C["ground"], "AI agent step"),
    "review": (C["goldenrod"], C["ink"], "Human review"),
    "approval": (C["goldenrod"], C["ink"], "Approval"),
    "human": (C["goldenrod"], C["ink"], "Person does it"),  # people are goldenrod; copper means a pain point
}


def esc(value):
    """XML-escape any text, quotes included, for element text and attribute values alike."""
    return _xml_escape(str(value), {'"': "&quot;", "'": "&apos;"})


def text_width(s, size, bold=False):
    """An estimate (on the wide side) of the rendered width of s in a serif at `size` px."""
    wide = sum(1 for ch in s if ch in "MWmw@%")
    narrow = sum(1 for ch in s if ch in "iljtf.,:;'|!() ")
    width = size * (0.53 * len(s) + 0.3 * wide - 0.24 * narrow)
    return width * 1.12 if bold else width


WARNINGS = []  # text that had to be shortened in the last draw(); main() prints them
ADVICE = []  # layout advice from the last draw(), such as a flow too wide to read; main() prints it


def wrap(s, size, width, max_lines=4, bold=False):
    """Greedy word wrap of s into lines no wider than width. Text longer than max_lines is cut,
    ending in an ellipsis, and recorded in WARNINGS so the caller can shorten it."""
    words, lines, cur = str(s).split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if cur and text_width(trial, size, bold) > width:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and text_width(last + "…", size, bold) > width:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"
        if str(s) not in WARNINGS:  # a box may be measured more than once
            WARNINGS.append(str(s))
    return lines or [""]


class Svg:
    def __init__(self):
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, fill, stroke=None, rx=10, dash=False, sw=1.5):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        if dash:
            st += ' stroke-dasharray="5 4"'
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}/>')

    def text(self, x, y, s, size=15, fill=C["ink"], weight=400, anchor="start", italic=False):
        style = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{fill}" text-anchor="{anchor}"{style}>{esc(s)}</text>')

    def lines(self, x, y, lines, size=15, fill=C["ink"], weight=400, anchor="middle", gap=1.25):
        for i, line in enumerate(lines):
            self.text(x, y + i * size * gap, line, size, fill, weight, anchor)

    def arrow(self, x1, y1, x2, y2, label=None, dash=False, color=C["walnut"]):
        dx = max(30.0, abs(x2 - x1) / 2)
        if x2 < x1 + 10:  # backward or vertical: loop out to the side
            dx = 60.0
        d = f"M{x1:.1f},{y1:.1f} C{x1 + dx:.1f},{y1:.1f} {x2 - dx:.1f},{y2:.1f} {x2:.1f},{y2:.1f}"
        da = ' stroke-dasharray="5 4"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8"{da} marker-end="url(#arrow)"/>')
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 6
            w = text_width(label, 12) + 10
            self.rect(mx - w / 2, my - 12, w, 17, C["ground"], rx=4)
            self.text(mx, my + 1, label, 12, C["walnut"], anchor="middle", italic=True)

    def vertical(self, x, y1, y2):
        self.add(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{C["walnut"]}" '
                 'stroke-width="1.8" marker-end="url(#arrow)"/>')

    def poly(self, points, dash=False, color=C["walnut"]):
        """An arrow along straight segments through points (an orthogonal route)."""
        d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(points))
        da = ' stroke-dasharray="5 4"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8"{da} '
                 'stroke-linejoin="round" marker-end="url(#arrow)"/>')

    def tag(self, x, y, label):
        """A link label: small italic text on a ground-coloured patch, centred on (x, y)."""
        w = text_width(label, 12) + 10
        self.rect(x - w / 2, y - 9, w, 17, C["ground"], C["walnut"], rx=4, sw=0.6)
        self.text(x, y + 4, label, 12, C["walnut"], anchor="middle", italic=True)

    def render(self, width, height, title, desc):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" '
                f'width="{width:.0f}" height="{height:.0f}" font-family="{esc(FONT)}" role="img">\n'
                f'<title>{esc(title)}</title>\n<desc>{esc(desc)}</desc>\n'
                '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
                f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{C["walnut"]}"/>'
                '</marker></defs>\n'
                f'<rect width="100%" height="100%" rx="18" fill="{C["ground"]}"/>\n')
        return head + "\n".join(self.parts) + "\n</svg>\n"


def square(svg_text):
    """The same SVG padded to a square, centred, for previews that crop to a square."""
    m = re.search(r'viewBox="0 0 (\d+) (\d+)" width="\d+" height="\d+"', svg_text)
    w, h = int(m.group(1)), int(m.group(2))
    side = max(w, h)
    return svg_text.replace(m.group(0), f'viewBox="{-(side - w) / 2:.0f} {-(side - h) / 2:.0f} {side} {side}" '
                                        f'width="{side}" height="{side}"', 1)


def header(svg, spec, width):
    """Draw the title and subtitle; return the y where the body starts."""
    y = 46
    title = spec.get("title", "")
    if title:
        for line in wrap(title, 26, width - 80, 2, bold=True):
            svg.text(40, y, line, 26, weight=600)
            y += 32
    sub = spec.get("subtitle")
    if sub:
        for line in wrap(sub, 15, width - 80, 3):
            svg.text(40, y, line, 15, C["walnut"])
            y += 20
    return y + 14


def legend(svg, x, y, entries):
    """Small swatches with labels from x; return the x after the last one."""
    for fill, label in entries:
        svg.rect(x, y - 11, 16, 14, fill, C["walnut"], rx=3, sw=1)
        svg.text(x + 22, y, label, 13)
        x += 22 + text_width(label, 13) + 22
    return x


def need(spec, key, kind):
    value = spec.get(key)
    if not value:
        raise ValueError(f"a {kind} spec needs a non-empty `{key}`")
    return value


# ---------- flow ----------

MAX_FLOW_COLUMNS = 7  # about 2,000px: wider prints too small to read in a document
FLOW_BOX_W = 150


def only_when(condition):
    """'Only when ...' for a blueprint step's condition, reading right whether or not the spec
    already starts with 'only when', or starts with a word like 'during' that needs no 'when'."""
    c = str(condition).strip()
    if c.lower().startswith("only "):
        c = c[5:].lstrip()
        if c.lower().startswith("when "):
            c = c[5:].lstrip()
    first = c.split(" ", 1)[0].lower()
    return ("Only " if first in ("during", "while", "for", "until", "in", "if", "after", "before") else "Only when ") + c


def fit_line(s, size, width):
    """s on one line no wider than width: cut at a word, or inside a long word, ending in an ellipsis."""
    line = wrap(s, size, width, 1)[0]
    if text_width(line, size) > width:
        if str(s) not in WARNINGS:
            WARNINGS.append(str(s))
        while line and text_width(line + "…", size) > width:
            line = line[:-1]
        line = line.rstrip() + "…"
    return line


def crossings(drawn, pos, names):
    """A warning for each link segment in drawn [(from, to, points)] that runs through a step box."""
    out = []
    for a, b, pts in drawn:
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            for sid, (x, y, w, h) in pos.items():
                if (x + 1 < max(x1, x2) and min(x1, x2) < x + w - 1
                        and y + 1 < max(y1, y2) and min(y1, y2) < y + h - 1):
                    out.append(f"the link from {names[a]!r} to {names[b]!r} crosses {names[sid]!r}; "
                               "move one of them to another column or lane")
    return out


LINE_GAP = 4  # px: lines this close read as one line


def shared_lines(a, b, pts, drawn):
    """How many places a link from a to b would be mistaken for another link in drawn.

    Links out of one step may share a line until they part, and links into one step once they
    meet. Any other two links must not run along the same line, and may cross only in mid-line:
    a crossing at a corner reads as a junction, so work seems to turn onto the other link."""
    def segments(points):
        return [(p, q) for p, q in zip(points, points[1:]) if p != q]

    def within(v, lo_hi, slack):
        return min(lo_hi) - slack <= v <= max(lo_hi) + slack
    count = 0
    for a2, b2, pts2 in drawn:
        if a2 == a or b2 == b:
            continue
        for (x1, y1), (x2, y2) in segments(pts):
            for (u1, v1), (u2, v2) in segments(pts2):
                flat, flat2 = abs(y1 - y2) < 1, abs(v1 - v2) < 1
                if flat == flat2:  # parallel: the same line, over a stretch both cover
                    apart = abs(y1 - v1) if flat else abs(x1 - u1)
                    p, q = ((x1, x2), (u1, u2)) if flat else ((y1, y2), (v1, v2))
                    count += apart <= LINE_GAP and min(max(p), max(q)) - max(min(p), min(q)) > 0
                else:  # they cross: at a corner of either, it reads as a junction
                    cx, cy = (u1, y1) if flat else (x1, v1)
                    if (within(cx, (x1, x2), LINE_GAP) and within(cy, (y1, y2), LINE_GAP)
                            and within(cx, (u1, u2), LINE_GAP) and within(cy, (v1, v2), LINE_GAP)):
                        corners = pts[1:-1] + pts2[1:-1]
                        count += any(abs(cx - x) <= LINE_GAP and abs(cy - y) <= LINE_GAP
                                     for x, y in corners)
    return count


MAX_LINK_LABEL = 72  # px of 12px text: two or three words


def label_spot(label, x, y, own, others, boxes):
    """Where to centre a link label: (x, y), or a clearer point on the link it names.

    own is that link's points, others the other links' points, boxes the rectangles the label
    must not cover (steps and the labels already placed). A label hiding a line that is not
    its own makes the reader follow the wrong link."""
    half = (text_width(label, 12) + 10) / 2

    def covered(cx, cy):
        left, right, top, bottom = cx - half, cx + half, cy - 9, cy + 8
        lines = sum(
            left < max(x1, x2) and min(x1, x2) < right and top < max(y1, y2) and min(y1, y2) < bottom
            for pts in others for (x1, y1), (x2, y2) in zip(pts, pts[1:]))
        return lines + 2 * sum(left < bx + bw and bx < right and top < by + bh and by < bottom
                               for bx, by, bw, bh in boxes)
    spots = [(x, y)]
    for (x1, y1), (x2, y2) in zip(own, own[1:]):
        length = abs(x2 - x1) + abs(y2 - y1)
        for step in range(12, int(length) - 11, 6):
            cx, cy = x1 + (x2 - x1) * step / length, y1 + (y2 - y1) * step / length
            # On a flat stretch the whole label must stay on it, or it reads as a neighbour's.
            if abs(y2 - y1) >= 1 or min(x1, x2) + half <= cx <= max(x1, x2) - half:
                spots.append((cx, cy))
    return min(spots, key=lambda p: (covered(*p), abs(p[0] - x) + abs(p[1] - y)))


def draw_flow(spec):
    lanes = need(spec, "lanes", "flow")
    steps = need(spec, "steps", "flow")
    lane_ids = [lane["id"] for lane in lanes]
    for s in steps:
        if s.get("lane") not in lane_ids:
            raise ValueError(f"step {s.get('id')!r} is in lane {s.get('lane')!r}, which is not in lanes")
        if s.get("mark") not in MARKS:
            raise ValueError(f"step {s.get('id')!r} has mark {s.get('mark')!r}; use one of "
                             + ", ".join(m for m in MARKS if m))
    ids = {s["id"] for s in steps}
    for link in spec.get("links", []):
        if link.get("from") not in ids or link.get("to") not in ids:
            raise ValueError(f"link {link.get('from')!r} -> {link.get('to')!r} names a step that is not in steps")
    cols = [s.get("col", i) for i, s in enumerate(steps)]
    order = sorted(set(cols))
    if len(order) > MAX_FLOW_COLUMNS:
        ADVICE.append(f"this flow has {len(order)} columns, too wide to read on one screen; "
                      f"keep it to {MAX_FLOW_COLUMNS} by putting steps that happen at the same time "
                      "in one column, or move detail to the blueprint")
    col_index = {c: i for i, c in enumerate(order)}
    labelled = any(link.get("label") for link in spec.get("links", []))
    label_w, box_w = 130, FLOW_BOX_W
    # A forward link's label sits on its own last segment, between the source column's trunk
    # (16px right of the box) and the target, so the gap is wide enough for the widest label.
    # Link labels are capped, so one long label cannot widen every gap: keep them to a few words.
    link_labels = {k: fit_line(link["label"], 12, MAX_LINK_LABEL)
                   for k, link in enumerate(spec.get("links", [])) if link.get("label")}
    widest = max([text_width(t, 12) + 10 for t in link_labels.values()] or [0])
    gap_x = max(72, 16 + widest + 22) if labelled else 52
    width = max(40 + label_w + len(order) * (box_w + gap_x) + 20, 760)
    svg = Svg()
    top = header(svg, spec, width)
    boxes = {}
    for s, c in zip(steps, cols):
        lab = wrap(s.get("label", ""), 14, box_w - 20, bold=s.get("mark") in ("ai", "pain"))
        note = wrap(s["note"], 12, box_w - 20, 3) if s.get("note") else []
        h = 22 + len(lab) * 17.5 + (len(note) * 15 + 4 if note else 0)
        boxes[s["id"]] = {"lane": s["lane"], "col": col_index[c], "lab": lab, "note": note,
                          "h": h, "mark": s.get("mark")}
    # Steps that share a lane and column stack; a lane is as tall as its tallest stack, with
    # room above and below its boxes for the links that run along the lane's edges.
    stacks = {}
    for sid, b in boxes.items():
        stacks.setdefault((b["lane"], b["col"]), []).append(sid)
    lane_h = {}
    for lane in lane_ids:
        tallest = max([sum(boxes[i]["h"] for i in group) + 10 * (len(group) - 1)
                       for (ln, _), group in stacks.items() if ln == lane] or [40])
        lane_h[lane] = tallest + 44
    y = top
    lane_y = {}
    for n, lane in enumerate(lanes):
        h = lane_h[lane["id"]]
        lane_y[lane["id"]] = y
        svg.rect(40, y, width - 60, h, C["parchment"] if n % 2 == 0 else C["white"], rx=8)
        for i, line in enumerate(wrap(lane.get("label", lane["id"]), 15, label_w - 24, 3, bold=True)):
            svg.text(56, y + 26 + i * 19, line, 15, weight=600)
        y += h + 6
    height_body = y

    def col_x(c):
        return 40 + label_w + c * (box_w + gap_x)

    pos = {}
    for (lane, col), group in stacks.items():
        total = sum(boxes[i]["h"] for i in group) + 10 * (len(group) - 1)
        by = lane_y[lane] + (lane_h[lane] - total) / 2
        for sid in group:
            pos[sid] = (col_x(col), by, box_w, boxes[sid]["h"])
            by += boxes[sid]["h"] + 10
    # Channels: just inside the top and bottom edge of every lane, where no box reaches.
    channels = sorted([lane_y[ln] + 8 for ln in lane_ids] + [lane_y[ln] + lane_h[ln] - 8 for ln in lane_ids])
    # Each has a second line further from the edge, still clear of the boxes, for a link that
    # would otherwise run along another one.
    channels += [lane_y[ln] + 15 for ln in lane_ids] + [lane_y[ln] + lane_h[ln] - 15 for ln in lane_ids]
    # Links first, so boxes and labels sit on top of them.
    labels = []
    fan_out = {}  # forward links per step: where a step branches, a dot marks the split

    def clear_between(ax_right, bx_left, y):
        """True when no box lies across the line at height y between two x positions."""
        return not any(x < bx_left and x + w > ax_right and by - 4 < y < by + h + 4
                       for x, by, w, h in pos.values())
    fan_in = {}  # forward links per step: where they meet before it, a dot marks the join
    arrivals = {}  # target -> x where each forward link's last stretch into it begins
    drops = {}  # (target, x) -> channel heights of links that come down (or up) one line into it
    for link in spec.get("links", []):
        if boxes[link["to"]]["col"] > boxes[link["from"]]["col"]:
            fan_out[link["from"]] = fan_out.get(link["from"], 0) + 1
            fan_in[link["to"]] = fan_in.get(link["to"], 0) + 1
    drawn = []  # (from, to, points) of every link, for the check that no line crosses a step

    def route(a, b, pts, dash=False):
        svg.poly(pts, dash=dash)
        drawn.append((a, b, pts))

    trunks = {}  # step -> the x where its forward links turn, so its branches share one trunk

    def best(a, b, routes):
        """The route that crosses no box and shares no line with another link, else the least bad;
        among equals, the one listed first."""
        names_ = {sid: sid for sid in pos}
        return min(routes, key=lambda pts: (len(crossings([(a, b, pts)], pos, names_)),
                                            shared_lines(a, b, pts, drawn)))

    def fixed(link):
        """Links with only one way to go come first, so the others can keep clear of them."""
        ca, cb = boxes[link["from"]]["col"], boxes[link["to"]]["col"]
        if cb == ca:
            return True
        (ax, ay, aw, ah), (bx, by_, _, bh) = pos[link["from"]], pos[link["to"]]
        return cb > ca and abs(ay + ah / 2 - by_ - bh / 2) < 1 and clear_between(ax + aw, bx, ay + ah / 2)
    for k, link in sorted(enumerate(spec.get("links", [])), key=lambda kl: not fixed(kl[1])):
        a, b = link["from"], link["to"]
        ax, ay, aw, ah = pos[a]
        bx, by_, bw, bh = pos[b]
        am, bm = ay + ah / 2, by_ + bh / 2
        ca, cb = boxes[a]["col"], boxes[b]["col"]
        label = link_labels.get(k)
        labelled_before = len(labels)
        if cb > ca:  # forward: out the right side, through the gaps, never across a box
            # Branches from one step share a trunk just right of it; each branch's label sits on
            # its own last stretch into its target, so no label is on a line it shares.
            turn = ax + aw + (16 if labelled else gap_x / 2)
            turns = [turn, turn - 8, turn + 8]
            if a in trunks:
                turns.sort(key=lambda x: x != trunks[a])
            if abs(am - bm) < 1 and clear_between(ax + aw, bx, am):  # nothing in the way: straight
                pts = [(ax + aw, am), (bx, bm)]
                if label:  # near the target, unless another link joins this line before it
                    tw = (text_width(label, 12) + 10) / 2
                    labels.append((label, ax + aw + 14 + tw if fan_in[b] > 1 else bx - tw - 14, bm))
            elif cb == ca + 1:
                pts = best(a, b, [[(ax + aw, am), (g, am), (g, bm), (bx, bm)] for g in turns])
                labels.append((label, (pts[1][0] + bx) / 2, bm))
            else:
                ends = [bx - 8, bx - 15] if labelled else [bx - gap_x / 2 + d for d in (0, 8, -8)]
                near = sorted(channels, key=lambda cy: abs(cy - am) + abs(cy - bm))
                pts = best(a, b, [[(ax + aw, am), (g, am), (g, cy), (e, cy), (e, bm), (bx, bm)]
                                  for cy in near for g in turns for e in ends])
                g2, ch = pts[3]
                drops.setdefault((b, g2), []).append(ch)
                if label:
                    labels.append((label, g2 - (text_width(label, 12) + 10) / 2 - 14, ch))
            route(a, b, pts)
            if len(pts) > 2:
                trunks.setdefault(a, pts[1][0])
            arrivals.setdefault(b, []).append(pts[-2][0])
            if fan_out[a] > 1 and len(pts) > 2:
                svg.add(f'<circle cx="{pts[1][0]:.1f}" cy="{am:.1f}" r="3.5" fill="{C["walnut"]}"/>')
        elif cb == ca:  # same column: a straight arrow, down left of centre or up right of it
            lo, hi = min(ay, by_), max(ay + ah, by_ + bh)
            blocked = any(sid not in (a, b) and x == ax and lo < y < hi for sid, (x, y, w, h) in pos.items())
            if blocked:  # another step sits between them: out the right side, past it, in from the right
                d = 1 if by_ > ay else -1
                xr = ax + aw + 8
                route(a, b, [(ax + aw, am + 10 * d), (xr, am + 10 * d), (xr, bm - 10 * d), (bx + bw, bm - 10 * d)])
                labels.append((label, xr, (am + bm) / 2))
            elif by_ > ay:
                svg.vertical(ax + aw / 2 - 14, ay + ah, by_)
                drawn.append((a, b, [(ax + aw / 2 - 14, ay + ah), (ax + aw / 2 - 14, by_)]))
                labels.append((label, ax + aw / 2 - 14, (ay + ah + by_) / 2))
            else:
                svg.vertical(ax + aw / 2 + 14, ay, by_ + bh)
                drawn.append((a, b, [(ax + aw / 2 + 14, ay), (ax + aw / 2 + 14, by_ + bh)]))
                labels.append((label, ax + aw / 2 + 14, (ay + by_ + bh) / 2))
        else:  # backward, a rework loop: out the bottom, along the lane's bottom edge, into the target
            # It leaves and enters 42px right of centre, clear of the same-column links (14px either side).
            edge = lane_y[boxes[a]["lane"]] + lane_h[boxes[a]["lane"]]
            tx = bx + bw / 2 + 42
            pts = best(a, b, [[(ax + aw / 2 + 42, ay + ah), (ax + aw / 2 + 42, yb), (tx, yb),
                               (tx, by_ + bh if by_ + bh <= yb else by_)]
                              for yb in (edge - 8, edge - 13, edge - 18)])
            lane_bottom = pts[1][1]
            route(a, b, pts, dash=True)
            if label:  # by the target end, so it reads with the step the work goes back to
                labels.append((label, tx + (text_width(label, 12) + 10) / 2 + 8, lane_bottom))
        for i in range(labelled_before, len(labels)):
            labels[i] = (*labels[i], drawn[-1][2])
    names = {s["id"]: s.get("label", s["id"]) for s in steps}
    ADVICE.extend(crossings(drawn, pos, names))  # a safety net: the routing above should avoid them
    for n, (a, b, pts) in enumerate(drawn):
        if shared_lines(a, b, pts, drawn[:n]):
            ADVICE.append(f"the link from {names[a]!r} to {names[b]!r} runs along or meets another link, "
                          "so it is unclear which goes where; move a step to another column, or use fewer links")
    for (sid, x), heights in drops.items():  # links sharing one vertical stretch: a dot where each joins
        bm = pos[sid][1] + pos[sid][3] / 2
        for side in ([h for h in heights if h < bm], [h for h in heights if h > bm]):
            for h in sorted(set(side), key=lambda h: abs(h - bm))[:-1]:  # all but the one from farthest
                svg.add(f'<circle cx="{x:.1f}" cy="{h:.1f}" r="3.5" fill="{C["walnut"]}"/>')
    for sid in names:  # a branch with no label beside one with a label reads as a mistake
        out = [link for link in spec.get("links", []) if link["from"] == sid
               and boxes[link["to"]]["col"] > boxes[sid]["col"]]
        if len(out) > 1 and any(link.get("label") for link in out) and not all(link.get("label") for link in out):
            ADVICE.append(f"step {names[sid]!r} has links out with and without a label; label every branch")
    for sid, starts in arrivals.items():  # one link joining another's last stretch: a dot at the join
        first = min(starts)
        for x in starts:
            if first + 1 < x < pos[sid][0] - 9:
                svg.add(f'<circle cx="{x:.1f}" cy="{pos[sid][1] + pos[sid][3] / 2:.1f}" r="3.5" fill="{C["walnut"]}"/>')
    for sid, (x, by, w, h) in pos.items():
        b = boxes[sid]
        fill, tc, _ = MARKS[b["mark"]]
        svg.rect(x, by, w, h, fill, C["walnut"], rx=10, dash=b["mark"] == "wait")
        svg.lines(x + w / 2, by + 22, b["lab"], 14, tc, 600 if b["mark"] in ("ai", "pain") else 400)
        for i, line in enumerate(b["note"]):
            svg.text(x + w / 2, by + 22 + len(b["lab"]) * 17.5 + i * 15, line, 12, tc, anchor="middle", italic=True)
    placed = []  # the rectangles of the labels drawn so far
    for label, lx, ly, own in labels:
        if label:
            lx, ly = label_spot(label, lx, ly, own, [pts for _, _, pts in drawn if pts is not own],
                                list(pos.values()) + placed)
            svg.tag(lx, ly, label)
            w = text_width(label, 12) + 10
            placed.append((lx - w / 2, ly - 9, w, 17))
    used = [MARKS[m][::2] for m in ("ai", "human", "system", "wait", "pain")
            if any(b["mark"] == m for b in boxes.values())]
    height = height_body + 16
    if used:
        legend(svg, 40, height + 6, [(f, l) for f, l in used])
        height += 30
    desc = spec.get("description") or "Flow of work: " + "; ".join(
        f"{lane.get('label', lane['id'])}: " + ", ".join(s.get("label", "") for s in steps if s["lane"] == lane["id"])
        for lane in lanes)
    return svg.render(width, height + 14, spec.get("title", "Flow"), desc)


# ---------- matrix ----------

def draw_matrix(spec):
    items = need(spec, "items", "matrix")
    xa, ya = spec.get("x", {}), spec.get("y", {})
    quads = spec.get("quadrants", ["", "", "", ""])
    if len(quads) != 4:
        raise ValueError("quadrants needs four names: top-left, top-right, bottom-left, bottom-right")
    for it in items:
        for k in ("x", "y"):
            v = it.get(k)
            if not isinstance(v, (int, float)) or not 1 <= v <= 5:
                raise ValueError(f"item {it.get('label')!r}: {k} must be a number from 1 to 5")
    side, key_w = 440, 380
    width = 40 + 60 + side + 40 + key_w + 30
    svg = Svg()
    top = header(svg, spec, width)
    gx, gy = 100, top + 10
    half = side / 2
    fills = [C["parchment"], C["goldenrod"], C["white"], C["parchment"]]
    for i, (qx, qy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        svg.rect(gx + qx * half, gy + qy * half, half - 4, half - 4, fills[i], rx=8)
        for j, line in enumerate(wrap(quads[i], 14, half - 30, 2, bold=True)):
            svg.text(gx + qx * half + 14, gy + qy * half + 24 + j * 17, line, 14, C["walnut"] if i != 1 else C["ink"], 600)
    # Axes.
    svg.add(f'<line x1="{gx}" y1="{gy + side + 6}" x2="{gx + side}" y2="{gy + side + 6}" stroke="{C["walnut"]}" stroke-width="1.5" marker-end="url(#arrow)"/>')
    svg.add(f'<line x1="{gx - 6}" y1="{gy + side}" x2="{gx - 6}" y2="{gy}" stroke="{C["walnut"]}" stroke-width="1.5" marker-end="url(#arrow)"/>')
    svg.text(gx, gy + side + 24, xa.get("low", ""), 12, C["walnut"])
    svg.text(gx + side, gy + side + 24, xa.get("high", ""), 12, C["walnut"], anchor="end")
    svg.text(gx + side / 2, gy + side + 44, xa.get("label", ""), 14, weight=600, anchor="middle")
    cy = gy + side / 2
    svg.add(f'<text x="{gx - 22}" y="{cy}" font-size="14" font-weight="600" fill="{C["ink"]}" text-anchor="middle" '
            f'transform="rotate(-90 {gx - 22} {cy})">{esc(ya.get("label", ""))}</text>')
    svg.add(f'<text x="{gx - 22}" y="{gy + side}" font-size="12" fill="{C["walnut"]}" text-anchor="start" '
            f'transform="rotate(-90 {gx - 22} {gy + side})">{esc(ya.get("low", ""))}</text>')
    svg.add(f'<text x="{gx - 22}" y="{gy}" font-size="12" fill="{C["walnut"]}" text-anchor="end" '
            f'transform="rotate(-90 {gx - 22} {gy})">{esc(ya.get("high", ""))}</text>')
    # Points: numbered discs; nudge apart ones that land on the same spot.
    placed = []
    for n, it in enumerate(items, 1):
        # A score of exactly 3 would sit on a quadrant line: put it just on the higher side.
        ix = it["x"] + (0.15 if it["x"] == 3 else 0)
        iy = it["y"] + (0.15 if it["y"] == 3 else 0)
        px = gx + (ix - 0.5) / 5 * side
        py = gy + side - (iy - 0.5) / 5 * side
        for _ in range(12):
            if all(math.hypot(px - qx, py - qy) >= 30 for qx, qy in placed):
                break
            px += 18
            py -= 10
        placed.append((px, py))
        hl = it.get("highlight")
        svg.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="14" fill="{C["blue"] if hl else C["olive"]}" '
                f'stroke="{C["ground"]}" stroke-width="2"/>')
        svg.text(px, py + 5, str(n), 14, C["ground"], 700, "middle")
    # Key.
    kx, ky = gx + side + 40, gy + 8
    svg.text(kx, ky, spec.get("keyTitle", "Key"), 15, weight=600)
    ky += 26
    for n, it in enumerate(items, 1):
        hl = it.get("highlight")
        svg.add(f'<circle cx="{kx + 11}" cy="{ky - 5}" r="11" fill="{C["blue"] if hl else C["olive"]}"/>')
        svg.text(kx + 11, ky, str(n), 12, C["ground"], 700, "middle")
        lab = wrap(it.get("label", ""), 14, key_w - 40, 2, bold=True)
        svg.lines(kx + 30, ky, lab, 14, C["blue"] if hl else C["ink"], 600, "start")
        ky += len(lab) * 17.5
        if it.get("note"):
            note = wrap(it["note"], 12, key_w - 40, 3)
            for line in note:
                svg.text(kx + 30, ky, line, 12, C["walnut"], italic=True)
                ky += 15
        ky += 10
    height = max(gy + side + 62, ky + 10)
    desc = spec.get("description") or (
        f"Matrix of {xa.get('label', 'x')} against {ya.get('label', 'y')}: " + "; ".join(
            f"{it.get('label')} ({xa.get('label', 'x')} {it['x']}, {ya.get('label', 'y')} {it['y']})" for it in items))
    return svg.render(width, height, spec.get("title", "Matrix"), desc)


# ---------- blueprint ----------

def draw_blueprint(spec):
    steps = need(spec, "steps", "blueprint")
    for s in steps:
        if s.get("kind", "ai") not in STEP_KINDS:
            raise ValueError(f"step {s.get('label')!r} has kind {s.get('kind')!r}; use one of {', '.join(STEP_KINDS)}")
    # Each column of the drawing holds one step, or several that are either/or ("or") or run at
    # the same time ("and").
    columns = []  # [(None | "or" | "and", [step indexes])]
    for i, step in enumerate(steps):
        how = "or" if step.get("or") else "and" if step.get("and") else None
        if not how:
            columns.append((None, [i]))
            continue
        if step.get("or") and step.get("and"):
            raise ValueError(f"step {step.get('label')!r} has both or and and; use one")
        if not columns:
            raise ValueError(f"the first step, {step.get('label')!r}, has {how}, but there is no step before it")
        before, members = columns[-1]
        if before not in (None, how):
            raise ValueError(f"step {step.get('label')!r} has {how}, but the steps before it are joined with {before}")
        columns[-1] = (how, members + [i])
    for how, members in columns:
        if how == "and" and len({bool(steps[i].get("ends")) for i in members}) > 1:
            raise ValueError(f"the steps that run together with {steps[members[0]].get('label')!r} must all have "
                             "ends or none: work cannot both stop and go on")
        if how == "or" and sum(not steps[i].get("when") for i in members) > 1:
            raise ValueError(f"of the either/or steps with {steps[members[0]].get('label')!r}, only one may "
                             "have no when (it is drawn as Otherwise); say when the others run")

    def stops(members):
        return all(steps[i].get("ends") for i in members)

    def always(how, members):
        """True when every work item runs one of this column's ending steps."""
        unconditional = [not steps[i].get("when") for i in members]
        return stops(members) and any(unconditional)
    for how, members in columns[:-1]:  # otherwise no work item would ever reach the next step
        if always(how, members):
            raise ValueError(f"step {steps[members[0]].get('label')!r} has ends but no when, so nothing reaches "
                             "the steps after it; say when it runs, or make it the last step")
    if len(columns) > 1 and stops(columns[0][1]):
        ADVICE.append(f"the first step, {steps[0].get('label')!r}, ends the work item, so the arrow to the second "
                      "step seems to come from it; put the step that checks for this first")
    channels = spec.get("channels", [])
    conns = spec.get("connections", [])
    state = spec.get("state", [])
    people = spec.get("people", [])
    outputs = spec.get("outputs", [])
    for s in steps:
        for u in s.get("uses", []):
            if u not in conns:
                raise ValueError(f"step {s.get('label')!r} uses {u!r}, which is not in connections")
    per_row = min(4, len(columns))
    box_w, gap = 178, 40
    reject_x = 56  # a rejection box starts here, right of where arrows pass under its step
    side_w = 190
    inner = per_row * box_w + (per_row - 1) * gap
    width = 40 + side_w + 50 + inner + 50 + side_w + 40
    svg = Svg()
    y = header(svg, spec, width)
    if people:
        svg.text(40, y + 4, "People", 15, weight=600)
        px = 110
        for p in people:
            label, does = p.get("role", ""), p.get("does", "")
            w = max(text_width(label, 14, bold=True), text_width(does, 12)) + 28
            if px + w > width - 40:
                px = 110
                y += 50
            svg.rect(px, y - 16, w, 42, C["white"], C["walnut"], rx=21, sw=1)
            svg.text(px + w / 2, y + 1, label, 14, weight=600, anchor="middle")
            svg.text(px + w / 2, y + 17, does, 12, C["walnut"], anchor="middle", italic=True)
            px += w + 12
        y += 52

    def layout(s, how):
        """The parts of a step box, top to bottom, and its height."""
        lab = wrap(s.get("label", ""), 15, box_w - 24, 3, bold=True)
        cond = only_when(s["when"]) if s.get("when") else "Otherwise" if how == "or" else ""
        when = wrap(cond, 12, box_w - 24, 3, bold=True) if cond else []
        does = wrap(s.get("does", ""), 12, box_w - 24, 6) if s.get("does") else []
        ends = wrap("Ends here: " + str(s["ends"]), 12, box_w - 24, 3, bold=True) if s.get("ends") else []
        chips, cx, rows = [], 0, 1
        for u in s.get("uses", []):
            w = min(text_width(u, 11) + 14, box_w - 24)
            if cx and cx + w > box_w - 24:
                cx, rows = 0, rows + 1
            chips.append((u, cx, rows, w))
            cx += w + 5
        h = 44 + len(lab) * 18 + len(when) * 15 + len(does) * 15 + (rows * 21 + 6 if chips else 0)
        h += len(ends) * 15 + 6 if ends else 0
        # A person rejects; an AI step or a task just may not succeed.
        lead = "If rejected: " if s.get("kind") in ("review", "approval") else "If it fails: "
        no = wrap(lead + str(s["rejected"]), 12, box_w - reject_x - 16, 6) if s.get("rejected") else []
        return lab, when, does, chips, ends, h, no, len(no) * 15 + 12

    def stack_height(how, members):
        total = 0
        for i in members:
            parts = layout(steps[i], how)
            total += parts[5] + (16 + parts[7] if parts[6] else 0) + 10
        return total - 10 + (26 if how else 0)  # a frame's heading and padding

    def draw_step(i, number, how, x, y, h):
        step = steps[i]
        fill, tc, tag = STEP_KINDS[step.get("kind", "ai")]
        lab, when, does, chips, ends, _, no, no_h = layout(step, how)
        dash = bool(when)
        svg.rect(x, y, box_w, h, fill, C["walnut"], rx=12, dash=dash, sw=2 if dash else 1.5)
        svg.text(x + 12, y + 20, f"{number}  ·  {tag}", 12, tc, 600)
        ty = y + 44
        svg.lines(x + 12, ty, lab, 15, tc, 600, "start", 1.2)
        ty += len(lab) * 18
        for line in when:
            svg.text(x + 12, ty, line, 12, tc, 600, italic=True)
            ty += 15
        for line in does:
            svg.text(x + 12, ty, line, 12, tc, italic=True)
            ty += 15
        for u, cx, r, w in chips:  # the connections this step uses, as small tags
            cy = ty + (r - 1) * 21 - 4
            svg.rect(x + 12 + cx, cy, w, 17, C["parchment"], C["walnut"], rx=8, sw=0.8)
            svg.text(x + 12 + cx + w / 2, cy + 12.5, u if text_width(u, 11) + 14 <= w else u[:20] + "…", 11, anchor="middle")
        for n, line in enumerate(ends):
            svg.text(x + 12, y + h - 10 - (len(ends) - 1 - n) * 15, line, 12, tc, 600)
        if no:  # the rejection path: down out of the step into what happens instead
            top = y + h + 16
            svg.poly([(x + reject_x + 20, y + h), (x + reject_x + 20, top)])
            svg.rect(x + reject_x, top, box_w - reject_x, no_h, C["white"], C["copper"], rx=8, sw=2)
            for n, line in enumerate(no):
                svg.text(x + reject_x + 8, top + 17 + n * 15, line, 12, C["ink"])

    sx0 = 40 + side_w + 50
    rows = [columns[i:i + per_row] for i in range(0, len(columns), per_row)]
    heights = [max(stack_height(*col) for col in row) for row in rows]
    body_top = y + 10
    svg.text(sx0, body_top - 2, f"The thunk's steps: one work item = {spec.get('workItem', 'one request')}", 15, weight=600)
    ry = body_top + 14
    pos = []  # per column: (x, y, w, h) of what arrows join, whether it leaves from the side, its row's bottom
    number = 0
    for row, rh in zip(rows, heights):
        for j, (how, members) in enumerate(row):
            x = sx0 + j * (box_w + gap)
            number += 1
            if how:  # a frame holds the steps, and arrows join the frame
                fh = stack_height(how, members)
                svg.rect(x - 7, ry, box_w + 14, fh + 6, "none", C["walnut"], rx=14, dash=how == "or", sw=1)
                svg.text(x, ry + 15, "One of these" if how == "or" else "All of these", 12, C["walnut"], 600)
                cy = ry + 26
                for k, i in enumerate(members):
                    h = layout(steps[i], how)[5]
                    draw_step(i, f"{number}{chr(ord('a') + k)}", how, x, cy, h)
                    no = layout(steps[i], how)
                    cy += h + (16 + no[7] if no[6] else 0) + 10
                pos.append(((x - 7, ry, box_w + 14, fh + 6), True, ry + rh + 6, ry + 26 + 30))
            else:
                i = members[0]
                parts = layout(steps[i], how)
                # A plain step is as tall as the row's other plain steps, so their arrows line up.
                h = parts[5] if parts[6] else max(layout(steps[c[1][0]], None)[5] for c in row
                                                    if not c[0] and not steps[c[1][0]].get("rejected"))
                draw_step(i, number, how, x, ry, h)
                pos.append(((x, ry, box_w, h), bool(parts[6]), ry + rh + 6, ry + 30))
        ry += rh + 46
    body_bottom = ry - 46
    lowest = body_bottom + (6 if any(how for how, _ in rows[-1]) else 0)  # a frame reaches a little lower
    for n in range(1, len(columns)):
        before = n - 1  # the column whose work items go on to this one: not one that ends them
        while before > 0 and stops(columns[before][1]):
            before -= 1
        (ax, ay, aw, ah), side, a_bottom, a_mid = pos[before]
        (bx, by, bw, bh), _, b_bottom, b_mid = pos[n]
        same_row = before // per_row == n // per_row
        # Where an arrow may run down past what is under the column: its own bottom edge when
        # nothing is there, else the gap to its right.
        down = [(ax + aw, a_mid), (ax + aw + 9, a_mid)] if side else [(ax + aw / 2, ay + ah)]
        dx = down[-1][0]
        if same_row and before == n - 1:
            y_at = min(a_mid, b_mid)
            svg.arrow(ax + aw, y_at, bx, y_at)
        elif same_row:  # past the columns that end: under them, in the row's gap
            # It comes in left of centre and runs higher than the arrow to the next row, which
            # may leave the same box, so the two never touch.
            low, into = a_bottom + 11, bx + min(39, bw / 2)
            lowest = max(lowest, low)
            svg.poly(down + [(dx, low), (into, low), (into, by + bh)])
        elif n // per_row - before // per_row > 1:  # past a whole row: down the right margin
            margin, above = sx0 + inner + 20, by - 22
            svg.poly(down + [(dx, a_bottom + 24), (margin, a_bottom + 24), (margin, above),
                             (bx + bw / 2, above), (bx + bw / 2, by)])
        else:  # next row: down from the last column, back to the first
            svg.poly(down + [(dx, a_bottom + 24), (bx + bw / 2, a_bottom + 24), (bx + bw / 2, by)])

    def column(x, title, entries, fill):
        svg.text(x, body_top - 2, title, 15, weight=600)
        cy = body_top + 14
        out = {}
        for e in entries:
            lab = wrap(e, 14, side_w - 24, 3)
            h = 18 + len(lab) * 17
            svg.rect(x, cy, side_w, h, fill, C["walnut"], rx=8, sw=1)
            svg.lines(x + side_w / 2, cy + 22, lab, 14, C["ink"], 400, "middle")
            out[e] = (x, cy, side_w, h)
            cy += h + 10
        return out, cy

    chan_pos, chan_bottom = column(40, "Work comes in", channels or ["A request"], C["white"])
    conn_bottom = column(sx0 + inner + 50, "Connections", conns, C["parchment"])[1] if conns else body_top
    if pos:
        (fx, fy, fw, fh), _, _, first_mid = pos[0]
        for (cx, cy, cw, ch) in chan_pos.values():
            svg.arrow(cx + cw, cy + ch / 2, fx, first_mid)
    bottom = max(lowest, chan_bottom, conn_bottom) + 20
    if outputs:
        for line in wrap("Results: " + "; ".join(outputs), 14, width - sx0 - 40, 3, bold=True):
            svg.text(sx0, bottom + 6, line, 14, C["blue"], 600)
            bottom += 20
        bottom += 8
    if state:
        svg.text(40, bottom + 10, "Kept for each work item:", 15, weight=600)
        x, y2 = 40, bottom + 26
        for prop in state:
            w = text_width(prop, 13) + 22
            if x + w > width - 40:
                x = 40
                y2 += 34
            svg.rect(x, y2, w, 26, C["white"], C["walnut"], rx=13, sw=1)
            svg.text(x + w / 2, y2 + 18, prop, 13, anchor="middle")
            x += w + 8
        bottom = y2 + 30
    kinds = [k for k in ("ai", "review", "approval", "human") if any(s.get("kind", "ai") == k for s in steps)]
    entries = [(STEP_KINDS[k][0], STEP_KINDS[k][2]) for k in kinds]
    if any(s.get("when") for s in steps) or any(how == "or" for how, _ in columns):
        entries.append((C["white"], "Dashed: only for some work items"))
    if conns:
        entries.append((C["parchment"], "Connection"))
    legend(svg, 40, bottom + 26, entries)
    height = bottom + 50
    def told(i, number):
        step = steps[i]
        return (f"{number}. {step.get('label')} ({STEP_KINDS[step.get('kind', 'ai')][2]}"
                + (", o" + only_when(step["when"])[1:] if step.get("when") else "")
                + (f"; ends here: {step['ends']}" if step.get("ends") else "")
                + (f"; if rejected: {step['rejected']}" if step.get("rejected") else "") + ")")
    said = []
    for n, (how, members) in enumerate(columns, 1):
        if how:
            said.append((" or " if how == "or" else " and at the same time ").join(
                told(i, f"{n}{chr(ord('a') + k)}") for k, i in enumerate(members)))
        else:
            said.append(told(members[0], n))
    desc = spec.get("description") or (
        f"A thunk for {spec.get('workItem', 'each request')}. Steps: " + "; ".join(said)
        + (". Connections: " + ", ".join(conns) if conns else "") + ".")
    return svg.render(width, height, spec.get("title", "Blueprint"), desc)


# ---------- compare ----------

def draw_compare(spec):
    left, right = need(spec, "left", "compare"), need(spec, "right", "compare")
    col_w, gutter = 400, 80
    width = 40 + col_w + gutter + col_w + 40
    svg = Svg()
    y = header(svg, spec, width)

    def col(x, side, new):
        svg.rect(x, y, col_w, 50, C["olive"] if new else C["parchment"], rx=12)
        svg.text(x + 20, y + 32, side.get("title", ""), 19, C["ground"] if new else C["ink"], 600)
        cy = y + 66
        for i, it in enumerate(side.get("items", [])):
            emph = i == side.get("emphasis")  # only the one thing to emphasize is blue
            lab = wrap(it, 15, col_w - 50, 3, bold=emph)
            h = 20 + len(lab) * 19
            edge = C["blue"] if emph else C["olive"] if new else C["walnut"]
            svg.rect(x, cy, col_w, h, C["white"], edge, rx=10, sw=1.5 if emph or new else 1)
            svg.lines(x + 22, cy + 24, lab, 15, C["blue"] if emph else C["ink"], 600 if emph else 400, "start", 1.27)
            cy += h + 10
        return cy

    lb = col(40, left, False)
    rb = col(40 + col_w + gutter, right, True)
    svg.arrow(40 + col_w + 12, y + 25, 40 + col_w + 68, y + 25)
    height = max(lb, rb) + 20
    if spec.get("note"):
        for line in wrap(spec["note"], 15, width - 80, 2):
            svg.text(40, height + 4, line, 15, C["walnut"], italic=True)
            height += 20
        height += 10
    desc = spec.get("description") or (f"{left.get('title')}: " + "; ".join(left.get("items", []))
                                       + f". {right.get('title')}: " + "; ".join(right.get("items", [])) + ".")
    return svg.render(width, height, spec.get("title", "Compare"), desc)


# ---------- layers ----------

def draw_layers(spec):
    layers = need(spec, "layers", "layers")
    side = spec.get("side")
    width = 980
    stack_w = width - 80 - (220 if side else 0)
    svg = Svg()
    y = header(svg, spec, width)
    top = y
    for i, layer in enumerate(layers):
        hl = layer.get("highlight")
        fill = C["olive"] if hl else (C["parchment"] if i % 2 == 0 else C["white"])
        tc = C["ground"] if hl else C["ink"]
        items = layer.get("items", [])
        chip_x0 = 40 + 220  # chips start right of the layer's label column
        chip_rows, x, rows = [], chip_x0, 1
        for it in items:
            w = text_width(it, 13) + 22
            if x + w > 40 + stack_w - 14:
                x, rows = chip_x0, rows + 1
            chip_rows.append((x, rows, it, w))
            x += w + 8
        h = max(62, 24 + rows * 32)
        svg.rect(40, y, stack_w, h, fill, C["walnut"], rx=12, sw=1)
        for j, line in enumerate(wrap(layer.get("label", ""), 16, 190, 3, bold=True)):
            svg.text(58, y + 28 + j * 19, line, 16, tc, 600)
        for x, r, it, w in chip_rows:
            cy = y + 16 + (r - 1) * 32
            svg.rect(x, cy, w, 24, C["ground"] if hl else C["white"], C["walnut"], rx=12, sw=0.8)
            svg.text(x + w / 2, cy + 17, it, 13, C["ink"], anchor="middle")
        y += h + 8
    if side:
        sx = 40 + stack_w + 16
        svg.rect(sx, top, 204, y - top - 8, C["goldenrod"], C["walnut"], rx=12, sw=1)
        for j, line in enumerate(wrap(side.get("label", ""), 16, 180, 3, bold=True)):
            svg.text(sx + 102, top + 30 + j * 19, line, 16, weight=600, anchor="middle")
        cy = top + 40 + 19 * len(wrap(side.get("label", ""), 16, 180, 3, bold=True))
        for it in side.get("items", []):
            for line in wrap(it, 13, 176, 3):
                svg.text(sx + 102, cy, line, 13, anchor="middle")
                cy += 17
            cy += 8
    desc = spec.get("description") or "Layers, top to bottom: " + "; ".join(
        f"{layer.get('label')}: " + ", ".join(layer.get("items", [])) for layer in layers)
    return svg.render(width, y + 12, spec.get("title", "Layers"), desc)


# ---------- roadmap ----------

def draw_roadmap(spec):
    phases = need(spec, "phases", "roadmap")
    w, gap = 200, 18
    width = max(760, 80 + len(phases) * (w + gap))
    svg = Svg()
    y = header(svg, spec, width)
    fills = [C["olive"], C["moss"], C["goldenrod"], C["copper"]]
    heads = [wrap(ph.get("label", ""), 15, w - 44, 3, bold=True) for ph in phases]
    ch = max(52, max(len(h) for h in heads) * 19 + (22 if any(ph.get("duration") for ph in phases) else 8) + 8)
    bottom = y
    for i, ph in enumerate(phases):
        x = 40 + i * (w + gap)
        fill = fills[i % 4]
        tc = C["ground"] if fill in (C["olive"], C["moss"]) else C["ink"]
        svg.add(f'<path d="M{x},{y} L{x + w - 14},{y} L{x + w + 4},{y + ch / 2} L{x + w - 14},{y + ch} L{x},{y + ch} z" fill="{fill}"/>')
        svg.lines(x + 14, y + 23, heads[i], 15, tc, 600, "start", 1.25)
        if ph.get("duration"):
            svg.text(x + 14, y + 23 + len(heads[i]) * 19, ph["duration"], 12, tc, italic=True)
        cy = y + ch + 24
        for it in ph.get("items", []):
            lab = wrap(it, 13, w - 22, 4)
            svg.text(x + 4, cy, "•", 13, C["walnut"], 700)
            svg.lines(x + 16, cy, lab, 13, C["ink"], 400, "start", 1.25)
            cy += len(lab) * 16.5 + 8
        bottom = max(bottom, cy)
    desc = spec.get("description") or "Phases: " + "; ".join(
        f"{p.get('label')} ({p.get('duration', '')}): " + ", ".join(p.get("items", [])) for p in phases)
    return svg.render(width, bottom + 10, spec.get("title", "Roadmap"), desc)


KINDS = {"flow": draw_flow, "matrix": draw_matrix, "blueprint": draw_blueprint,
         "compare": draw_compare, "layers": draw_layers, "roadmap": draw_roadmap}

# Built-in concept diagrams: the general ideas, drawn from Thunk.AI's published guides.
CONCEPTS = {
    "five-crews": {
        "kind": "compare",
        "title": "Token-Powered Applications",
        "subtitle": "The architects, developers, users and support crews become AI agents that build, run and manage it. A person steers.",
        "note": "The old way's cost and capacity scale with headcount; the new way's with tokens.",
        "left": {"title": "The old way: five crews of people", "items": [
            "Designers decide what the application should do",
            "Architects design how it is built",
            "Developers build it, in code",
            "Employees learn its screens and do the work in it",
            "Support teams watch it, diagnose it and fix it"]},
        "right": {"title": "The new way: a person steers", "emphasis": 0, "items": [
            "A person steers: the purpose, the rules, and whether the result is right",
            "Agents build it: design the steps, write the tools and the tests",
            "Agents run it: carry out every case, end to end",
            "Agents manage it: watch for errors, diagnose and fix them"]},
    },
    "token-os": {
        "kind": "layers",
        "title": "The Token-Powered Operating System",
        "subtitle": "Applications run on one shared platform layer. Each application holds only its intent; "
                    "Thunk.AI is the common runtime for them.",
        "layers": [
            {"label": "Employees and their agents", "items": ["Claude, Copilot, ChatGPT", "chat", "email", "forms"]},
            {"label": "Skills, tools and workflows", "items": ["each thunk's tools", "workflow requests", "plugins"]},
            {"label": "Common runtime: Thunk.AI", "highlight": True, "items": [
                "application model", "workflow engine", "AI Guardian", "testing", "monitoring", "governance"]},
            {"label": "Data and content systems", "items": ["systems of record", "databases", "documents", "SaaS apps"]},
        ],
        "side": {"label": "A few people steering", "items": [
            "set the intent", "approve at the gates", "review the tests", "judge the results"]},
    },
    "options": {
        "kind": "matrix",
        "title": "The Options for Agentic Automation",
        "subtitle": "Where each approach usually lands: who has to build it, and how reliably it runs real business processes.",
        "x": {"label": "Who builds and changes it", "low": "Engineers", "high": "Process owners"},
        "y": {"label": "Reliability in production", "low": "Demo-grade", "high": "Production-grade"},
        "quadrants": ["Reliable, but slow and costly to build",
                      "Reliable, and owned by the business", "Hard to build and hard to trust",
                      "Easy to start, hard to trust"],
        "keyTitle": "Approaches",
        "items": [
            {"label": "Custom code and agent frameworks", "x": 1.3, "y": 3.2,
             "note": "Full control; your engineers own reliability, testing and upkeep"},
            {"label": "Vendor forward-deployed engineers", "x": 1.8, "y": 3.8,
             "note": "Works for one workflow; every change waits for the vendor"},
            {"label": "Developer workflow tools with AI steps", "x": 2.4, "y": 2.4,
             "note": "Visual building, but technical, and AI is one integration among many"},
            {"label": "Copilots and assistant-builders", "x": 4.3, "y": 1.7,
             "note": "Quick for personal and single-agent tasks; run-to-run variability"},
            {"label": "AI workflow platform (Thunk.AI)", "x": 4.4, "y": 4.6, "highlight": True,
             "note": "No-code workflows of agent steps, reliability built into the runtime, "
                     "and the Forward Deployed Agent to build them"},
        ],
    },
    "anatomy": {
        "kind": "blueprint",
        "title": "Anatomy of a Thunk",
        "subtitle": "A thunk is an AI workflow that runs one business process, step by step, for each work item.",
        "workItem": "one expense receipt",
        "channels": ["Email", "Upload or form", "An employee's agent"],
        "people": [{"role": "Process owner", "does": "steers and approves the design"},
                   {"role": "Reviewer", "does": "handles exceptions"},
                   {"role": "Employees", "does": "send receipts, get answers"}],
        "steps": [
            {"label": "Read the receipt", "kind": "ai", "does": "extract vendor, date, amount, category"},
            {"label": "Check the policy", "kind": "ai", "does": "compare with the expense policy", "uses": ["Policy documents"]},
            {"label": "Review exceptions", "kind": "review", "when": "it is out of policy",
             "does": "a person decides whether to allow it"},
            {"label": "File the expense", "kind": "ai", "does": "record it and tell the employee", "uses": ["Finance system"]},
        ],
        "connections": ["Policy documents", "Finance system"],
        "state": ["Vendor", "Date", "Amount", "Category", "Within policy?", "Reviewer decision"],
    },
    "journey": {
        "kind": "roadmap",
        "title": "From Idea to Production",
        "subtitle": "The path for each process.",
        "phases": [
            {"label": "Choose", "items": [
                "Pick a process people depend on", "Name the person who steers it", "Agree what success looks like"]},
            {"label": "Redesign", "items": [
                "Start from the outcome, not today's steps", "Decide which decisions need a person"]},
            {"label": "Build and test", "items": [
                "Real past cases become tests", "The Forward Deployed Agent builds the thunk",
                "Run the tests until they pass"]},
            {"label": "Prove it", "duration": "2-3 months", "items": [
                "A proof of concept on real cases", "Review the design and the results", "Run with approval gates on", "Measure before and after"]},
            {"label": "Widen", "duration": "ongoing", "items": [
                "Remove gates the evidence supports", "Publish to employees' agents",
                "Reuse connections and tools in the next process"]},
        ],
    },
}


def draw(spec):
    """The SVG for spec. Afterwards WARNINGS lists any text that was cut to fit."""
    kind = spec.get("kind")
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {', '.join(KINDS)}, not {kind!r}")
    WARNINGS.clear()
    ADVICE.clear()
    return KINDS[kind](spec)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", nargs="?", help="a JSON spec file, or - for standard input")
    ap.add_argument("--concept", choices=sorted(CONCEPTS), help="draw a built-in concept diagram")
    ap.add_argument("--spec-of", choices=sorted(CONCEPTS), help="print a concept's spec, to start your own from")
    ap.add_argument("--list", action="store_true", help="list the concepts and kinds")
    ap.add_argument("-o", "--out", help="the SVG file to write (default: standard output)")
    ap.add_argument("--square", action="store_true",
                    help="pad the drawing to a square, so a square preview (such as Quick Look) shows all of it")
    args = ap.parse_args(argv)
    if args.list:
        for name, spec in sorted(CONCEPTS.items()):
            print(f"concept {name}: {spec['kind']}: {spec['title']}")
        print("kinds: " + ", ".join(KINDS))
        return 0
    if args.spec_of:
        print(json.dumps(CONCEPTS[args.spec_of], indent=2))
        return 0
    if args.concept:
        spec = CONCEPTS[args.concept]
    elif args.spec:
        raw = sys.stdin.read() if args.spec == "-" else open(args.spec, encoding="utf-8").read()
        spec = json.loads(raw)
    else:
        ap.error("give a spec file or --concept")
    try:
        out = draw(spec)
    except (ValueError, KeyError, TypeError) as err:
        print(f"draw_diagram: {err}", file=sys.stderr)
        return 2
    if args.square:
        out = square(out)
    for text in dict.fromkeys(WARNINGS):
        print(f"draw_diagram: warning: cut to fit, shorten it or split it: {text!r}", file=sys.stderr)
    for text in dict.fromkeys(ADVICE):
        print(f"draw_diagram: warning: {text}", file=sys.stderr)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"wrote {args.out}")
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
