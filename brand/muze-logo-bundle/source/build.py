#!/usr/bin/env python3
"""Rebuild the outlined SVGs, transparent PNGs and preview from bundled fonts."""
from pathlib import Path
import hashlib
import json
import math
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
DESIGN = json.loads((ROOT / 'source/design.json').read_text())


def load_font(spec):
    f = TTFont(ROOT / spec['file'])
    if 'fvar' in f:
        f = instantiateVariableFont(f, spec['axes'], inplace=True)
    return f


def outline(font, char, size, x=0, baseline=0):
    glyphs = font.getGlyphSet()
    name = font.getBestCmap()[ord(char)]
    scale = size / font['head'].unitsPerEm
    transform = (scale, 0, 0, -scale, x, baseline)
    pen = SVGPathPen(glyphs)
    glyphs[name].draw(TransformPen(pen, transform))
    bounds = BoundsPen(glyphs)
    glyphs[name].draw(TransformPen(bounds, transform))
    return pen.getCommands(), bounds.bounds, glyphs[name].width * scale


def union(bounds):
    b = [a for a in bounds if a is not None]
    return min(a[0] for a in b), min(a[1] for a in b), max(a[2] for a in b), max(a[3] for a in b)


def build():
    for name, digest in DESIGN['font_sha256'].items():
        assert hashlib.sha256((ROOT / 'fonts' / name).read_bytes()).hexdigest() == digest, f'Font changed: {name}'
    main = load_font(DESIGN['main_font'])
    motto_font = load_font(DESIGN['motto_font'])
    wordmark = [outline(main, g['character'], g['font_size'], g['x'], g['baseline']) for g in DESIGN['wordmark']]
    dot = DESIGN['dot']
    r, cx, cy = dot['radius'], dot['cx'], dot['cy']
    dot_bounds = (cx-r, cy-r, cx+r, cy+r)
    main_bounds = union([g[1] for g in wordmark] + [dot_bounds])
    motto = DESIGN['motto']
    phrase, size = motto['text'], motto['font_size']
    individual = [outline(motto_font, c, size) for c in phrase]
    natural_width = sum(g[2] for g in individual[:-1]) + individual[-1][1][2] - individual[0][1][0]
    tracking = ((main_bounds[2]-main_bounds[0]) - natural_width) / (len(phrase)-1)
    top = min(g[1][1] for g in individual if g[1])
    baseline = main_bounds[3] + motto['gap_below_wordmark'] - top
    x = main_bounds[0] - individual[0][1][0]
    slogan = []
    for c, g in zip(phrase, individual):
        slogan.append(outline(motto_font, c, size, x, baseline))
        x += g[2] + tracking
    slogan_bounds = union([g[1] for g in slogan])
    assert abs(slogan_bounds[0]-main_bounds[0]) < 1e-6
    assert abs(slogan_bounds[2]-main_bounds[2]) < 1e-6
    (ROOT / 'svg').mkdir(exist_ok=True)
    (ROOT / 'png').mkdir(exist_ok=True)
    outputs = []
    for theme, colours in DESIGN['colours'].items():
        for with_motto in (False, True):
            name = f'muze-{theme}' + ('-with-motto' if with_motto else '')
            b = union([main_bounds, slogan_bounds] if with_motto else [main_bounds])
            p = DESIGN['padding']
            vb = (b[0]-p, b[1]-p, b[2]-b[0]+2*p, b[3]-b[1]+2*p)
            title = 'muze.nl' + (' — a solid company' if with_motto else '')
            content = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.6f} {vb[1]:.6f} {vb[2]:.6f} {vb[3]:.6f}" role="img" aria-labelledby="title">',
                       f'<title id="title">{escape(title)}</title>',
                       '<desc>Muze logo. All lettering is outlined; no external font required.</desc>',
                       f'<g fill="{colours["ink"]}">']
            content += [f'<path d="{path}"/>' for path, _, _ in wordmark if path]
            content += ['</g>', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colours["dot"]}"/>']
            if with_motto:
                content += [f'<g fill="{colours["motto"]}">']
                content += [f'<path d="{path}"/>' for path, _, _ in slogan if path]
                content += ['</g>']
            content += ['</svg>']
            svg = '\n'.join(content) + '\n'
            path = ROOT / 'svg' / (name + '.svg')
            path.write_text(svg)
            entry = {'name': name, 'viewBox': list(vb), 'png': {}}
            for label, width in DESIGN['png_widths'].items():
                height = round(width * vb[3] / vb[2])
                dest = ROOT / 'png' / f'{name}-{label}.png'
                # Supersampling gives clean thin strokes and consistent transparent edges.
                raw = cairosvg.svg2png(bytestring=svg.encode(), output_width=width*3, output_height=height*3)
                from io import BytesIO
                image = Image.open(BytesIO(raw)).convert('RGBA').resize((width, height), Image.Resampling.LANCZOS)
                image.save(dest)
                assert image.getextrema()[3][0] == 0, 'Transparent background missing'
                entry['png'][label] = [width, height]
            outputs.append(entry)
    metrics = {'wordmark_bounds': main_bounds, 'motto_bounds': slogan_bounds,
               'motto_tracking_master_units': tracking, 'motto_tracking_em': tracking/size,
               'motto_baseline': baseline, 'outputs': outputs}
    (ROOT / 'source/resolved-metrics.json').write_text(json.dumps(metrics, indent=2)+'\n')
    # Preview is a viewing aid only; all production assets retain transparency.
    preview = Image.new('RGB', (1440, 820), '#f7f4ee')
    draw = ImageDraw.Draw(preview)
    draw.rectangle((720, 0, 1440, 820), fill='#000000')
    for i, theme in enumerate(('black', 'white')):
        draw.text((i*720+48, 28), theme.upper() + ' / TRANSPARENT ASSETS', fill='#657080' if i==0 else '#aaaaaa')
        for j, suffix in enumerate(('', '-with-motto')):
            img = Image.open(ROOT/'png'/f'muze-{theme}{suffix}-medium.png')
            img.thumbnail((600, 230), Image.Resampling.LANCZOS)
            preview.paste(img, (i*720+48, 105+j*350), img)
            small = Image.open(ROOT/'png'/f'muze-{theme}{suffix}-small.png')
            small.thumbnail((160,100), Image.Resampling.LANCZOS)
            preview.paste(small,(i*720+48,330+j*350),small)
    preview.save(ROOT/'preview.png')
    print(json.dumps(metrics, indent=2))


if __name__ == '__main__':
    build()
