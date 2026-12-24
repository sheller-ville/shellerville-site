#!/usr/bin/env python3
"""Builds the case study pages from gen/specs.py.

    python3 gen/build.py                 build every page
    python3 gen/build.py rec ironman     build only these
    python3 gen/build.py --check         compare with the pages on disk, write nothing

Head, styles, nav, footer and scripts come from case-study-critbeat.html, so edit
those there. Copy lives in specs.py as plain text: the last two words of a line are
kept together and hyphenated words never break, both added here. Text that already
contains markup or &nbsp; is used as written.
CritBeat and the O3 operating system page are edited by hand, not built here.
"""
import difflib
import re
import sys
from html import escape
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from specs import PAGES  # noqa: E402

MARKS = [
    '<circle cx="28" cy="28" r="28" fill="#eb1000" filter="url(#paper-grain)"/>',
    '<rect width="56" height="56" fill="#077387" filter="url(#paper-grain)"/>',
    '<polygon points="28,6 54,50 2,50" fill="#ffbe00" filter="url(#paper-grain)"/>',
]


def attr(s):
    return escape(s, quote=False).replace('"', '&quot;')


def nwh(s):
    """Escape, and stop hyphenated words from breaking."""
    if '&nbsp;' in s or re.search(r'</?\w', s):
        return s
    return re.sub(r'\S*\w-\w\S*', r'<span class="nwh">\g<0></span>', escape(s, quote=False))


def t(s):
    """Copy as it appears on the page: nwh, plus no widow on the last line."""
    out = nwh(s)
    if '&nbsp;' in out or re.search(r'\w-\w\S*$', s):  # a hyphenated last word is long enough alone
        return out
    # last space that sits in the text, not inside a tag
    spots = [m.start() for m in re.finditer(r' (?![^<]*>)', out)]
    return out if not spots else out[:spots[-1]] + '&nbsp;' + out[spots[-1] + 1:]


def hero(h):
    if 'video' in h:
        return (f'<figure class="board hero" style="--still:url(images/{h["poster"]})"><div class="win">'
                f'<video class="launch" autoplay muted loop playsinline preload="metadata" '
                f'poster="images/{h["poster"]}" aria-label="{attr(h["alt"])}">'
                f'<source src="images/{h["video"]}" type="video/mp4"></video></div></figure>')
    return (f'<figure class="board hero"><div class="win"><img src="images/{h["img"]}" '
            f'alt="{attr(h["alt"])}"></div></figure>')


def main_html(p):
    o = []
    a = o.append
    a('<main class="o3 cb">\n  <section class="cs-head">\n    <div class="wrap in-copy">')
    a('      <a class="back" href="case-studies.html"><span class="arr" aria-hidden="true">←</span> All case studies</a>')
    a('      <ul class="tags" aria-label="Topics">' + ''.join(f'<li>{nwh(x)}</li>' for x in p['tags']) + '</ul>')
    a(f'      <h1 class="h2">{t(p["title"])}</h1>')
    a(f'      <p class="lede">{t(p["lede"])}</p>')
    a('      <dl class="cs-meta">')
    for k, v in (('Client', p['client']), ('My role', p['role']), ('Scope', p['scope'])):
        a(f'        <div><dt>{k}</dt><dd>{t(v)}</dd></div>')
    a('      </dl>\n    </div>\n  </section>')
    a('  <section class="cb-hero full">\n    <div class="wrap">')
    a('      ' + hero(p['hero']))
    a('    </div>\n  </section>')
    a('  <section class="section white">\n    <div class="wrap">\n      <div class="ps">')
    for label, key in (('The problem', 'problem'), ('The solution', 'solution')):
        h, body = p[key]
        a(f'        <div class="rv">\n          <p class="kicker k-black">{label}</p>')
        a(f'          <h2 class="h3">{t(h)}</h2>\n          <p>{t(body)}</p>\n        </div>')
    a('      </div>\n    </div>\n  </section>')
    r = p['results']
    a('  <section class="section dark res">\n    <div class="wrap">\n      <div class="sec-head rv">')
    a('        <p class="kicker k-white">The results</p>')
    a(f'        <h2 class="h2">{t(r["title"])}</h2>\n        <p class="lede">{t(r["lede"])}</p>\n      </div>')
    a(f'      <div class="stats rv" style="--n:{len(r["stats"])}">')
    for n, label in r['stats']:
        a(f'        <div><b>{escape(n, quote=False)}</b><p>{t(label)}</p></div>')
    a('      </div>')
    if r.get('quote'):
        q, who = r['quote']
        a(f'      <blockquote class="pull rv"><p>{t(q)}</p><cite>{escape(who, quote=False)}</cite></blockquote>')
    a('    </div>\n  </section>')
    a('  <section class="section paper bel-sec">\n    <div class="wrap">')
    a('      <div class="sec-head rv"><p class="kicker k-black">What I believe</p></div>\n      <ul class="beliefs">')
    for i, (h, body) in enumerate(p['beliefs']):
        a(f'        <li class="rv"><svg class="mk" viewBox="0 0 56 56" aria-hidden="true">{MARKS[i % 3]}</svg>'
          f'<h3 class="h3">{t(h)}</h3><p>{t(body)}</p></li>')
    a('      </ul>\n    </div>\n  </section>')
    w = p.get('work')  # leave out of a spec to skip the carousel section
    if w:
        slides = w['slides']
        cls = 'car rv' + (' wide' if w.get('wide') else '') + (' one' if len(slides) == 1 else '')
        a('  <section class="section paper cbwork">\n    <div class="wrap">\n      <div class="sec-head rv">')
        a('        <p class="kicker k-black">The work</p>')
        a(f'        <h2 class="h2">{t(w["title"])}</h2>\n        <p class="lede">{t(w["lede"])}</p>\n      </div>')
        a(f'      <div class="{cls}" aria-roledescription="carousel" aria-label="{attr(w["title"])}">\n        <ul class="track">')
        for i, (img, alt, cap) in enumerate(slides):
            lazy = ' loading="lazy"' if i else ''
            a(f'          <li class="sl"><img src="images/{img}" alt="{attr(alt)}"{lazy}><p class="cap">{escape(cap, quote=False)}</p></li>')
        a('        </ul>')
        if len(slides) > 1:
            a('        <div class="ctl">')
            a('          <button type="button" class="prev" aria-label="Previous"><span aria-hidden="true">←</span></button>')
            a(f'          <p class="count"><b>1</b> / {len(slides)}</p>')
            a('          <button type="button" class="next" aria-label="Next"><span aria-hidden="true">→</span></button>')
            a('        </div>')
        a('      </div>\n    </div>\n  </section>')
    b = p['how']
    a('  <section class="section paper built">\n    <div class="wrap">\n      <div class="sec-head rv">')
    a('        <p class="kicker k-black">How we did it</p>')
    a(f'        <h2 class="h2">{t(b["title"])}</h2>\n        <p class="lede">{t(b["lede"])}</p>\n      </div>')
    a('      <table class="stages moves">\n        <thead><tr><th scope="col">Move</th><th scope="col">What we did</th></tr></thead>\n        <tbody>')
    for i, (move, what) in enumerate(b['moves'], 1):
        a(f'          <tr class="rv"><th scope="row"><span class="n">{i}</span>{t(move)}</th><td>{t(what)}</td></tr>')
    a('        </tbody>\n      </table>\n    </div>\n  </section>')
    slug, title = p['next']
    a('  <section class="section paper next-cs">\n    <div class="wrap">')
    a(f'      <a class="next rv" href="case-study-{slug}.html">\n        <p class="kicker k-red">Next case study</p>')
    a(f'        <span class="h2">{nwh(title)}&nbsp;<span class="arr" aria-hidden="true">→</span></span>\n      </a>')
    a('      <a class="back rv" href="case-studies.html"><span class="arr" aria-hidden="true">←</span> All case studies</a>')
    a('    </div>\n  </section>\n')
    return '\n'.join(o) + '\n'


def one(pattern, text, new):
    out, n = re.subn(pattern, lambda _: new, text, flags=re.S)
    if n != 1:
        sys.exit(f'CritBeat template: expected one match for {pattern!r}, found {n}')
    return out


def build(p, template, css):
    s = one(r'<title>.*?</title>', template, f'<title>{escape(p["name"], quote=False)} / Christine Sheller</title>')
    s = one(r'<meta name="description" content="[^"]*">', s, f'<meta name="description" content="{attr(p["lede"])}">')
    s = s.replace('</style>', css + '</style>', 1)
    # everything from <main> to the shared subscribe band is the case study
    return one(r'<main class="o3 cb">.*?(?=  <section class="sub">)', s, main_html(p))


def run():
    args = sys.argv[1:]
    check = '--check' in args
    slugs = [x for x in args if x != '--check'] or list(PAGES)
    unknown = [x for x in slugs if x not in PAGES]
    if unknown:
        sys.exit(f'Not in specs.py: {", ".join(unknown)}')
    template = (SITE / 'case-study-critbeat.html').read_text(encoding='utf-8')
    css = (HERE / 'case-study.css').read_text(encoding='utf-8')
    changed = 0
    for slug in slugs:
        path = SITE / f'case-study-{slug}.html'
        new = build(PAGES[slug], template, css)
        old = path.read_text(encoding='utf-8') if path.exists() else ''
        same = new == old
        changed += not same
        print(f'{"same   " if same else "differs" if check else "written"} {path.name}')
        if check and not same:
            sys.stdout.writelines(difflib.unified_diff(old.splitlines(1), new.splitlines(1), 'on disk', 'from specs', n=0))
        if not check and not same:
            path.write_text(new, encoding='utf-8')
    if check and changed:
        sys.exit(1)


if __name__ == '__main__':
    run()
