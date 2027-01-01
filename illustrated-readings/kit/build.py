"""Build a standalone reading from the checked-out inputs. Python 3.10+."""
import argparse
import base64
import hashlib
import html
import json
import re
from pathlib import Path
import xml.etree.ElementTree as ET

from display import format_slide

KIT = Path(__file__).resolve().parent
READINGS = KIT.parent / 'readings'
FAMILIES = [[f'{family}{n}' for n in range(1, count + 1)]
            for family, count in zip('ABCDE', (3, 3, 3, 3, 4))]
MONTHS = 'January February March April May June July August September October November December'.split()


def load(slug):
    if not re.fullmatch('[a-z0-9-]+', slug):
        raise ValueError('Expected a reading folder name')
    folder = READINGS / slug
    root = ET.parse(folder / 'presentation.xml').getroot()
    starts = json.loads((folder / 'boundaries.json').read_bytes())
    sizes = json.loads((folder / 'sizes.json').read_bytes())
    slides, offsets, ids = [], [], set()
    for section in root:
        if section.tag != 'section' or not len(section):
            raise ValueError('Expected a nonempty section')
        offsets.append(len(slides) + 1)
        for slide in section:
            key = slide.attrib['id']
            if slide.tag != 'slide' or key in ids or not re.fullmatch(r'[\w-]+', key):
                raise ValueError(f'Invalid or duplicate slide {key}')
            ids.add(key)
            if not slide.get('refs') or [b.tag for b in slide] not in (
                    ['headline'], ['headline', 'support']):
                raise ValueError(f'Check references and blocks on {key}')
            for block in slide:
                if not ''.join(block.itertext()).strip() or any(
                        e.tag != 'em' or e.attrib or len(e) for e in block):
                    raise ValueError(f'Invalid text or emphasis on {key}')
            format_slide(slide)
            slides.append(slide)
    if not slides or starts != offsets or any(type(i) is not int for i in starts):
        raise ValueError('Boundaries must equal the one-based section starts')
    for number, size in sizes.items():
        if str(int(number)) != number or not 1 <= int(number) <= len(slides) or (
                type(size) not in (int, float) or not 0 < size <= 100):
            raise ValueError(f'Invalid size override {number}')
    return root.attrib, slides, starts, sizes


def header(meta):
    fields = {key.upper(): value for key, value in meta.items()}
    date = fields['DATE']
    if re.fullmatch(r'\d{4}-\d\d-\d\d', date):
        year, month, day = date.split('-')
        fields['DATE'] = f'{MONTHS[int(month)-1]} {int(day)}, {year}'
    template = (KIT / 'header.html').read_text(encoding='utf-8')
    return re.sub(r'\{\{([A-Z]+)\}\}', lambda m: html.escape(fields[m[1]]), template)


def render(slug):
    meta, slides, starts, sizes = load(slug)
    parts = [header(meta), f'<small>1 / {len(slides)}</small><select aria-label="Go to slide">']
    for i, slide in enumerate(slides):
        title = ' '.join(''.join(b.itertext()) for b in slide)
        parts.append(f'<option value="{i}">{i+1}. {html.escape(title[:32])}</option>')
    parts.append('</select></label></header>')
    for family in FAMILIES:
        for key in family:
            raw = (KIT / 'theme' / (key + '.webp')).read_bytes()
            data = base64.b64encode(raw).decode('ascii')
            hide = ' hidden' if key != 'A1' else ''
            parts.append(f'<img id="{key}" alt=""{hide} src="data:image/webp;base64,{data}">')
    for i, slide in enumerate(slides, 1):
        if i == 1:
            parts.append('<div>')
        refs = html.escape(slide.attrib['refs'])
        parts.append(f'<article id="{slide.attrib["id"]}" data-refs="{refs}" aria-label="{i}">')
        for block in slide:
            tag = 'h2' if block.tag == 'headline' else 'p'
            size = sizes.get(str(i)) if tag == 'h2' else None
            style = f' style="font-size:{size}cqw"' if size else ''
            inner = html.escape(block.text or '', quote=False) + ''.join(
                ET.tostring(e, encoding='unicode') for e in block)
            parts.append(f'<{tag}{style}>{inner}</{tag}>')
        parts.append('</article>')
    parts.extend(['</div><script>', f'const starts={starts}, families={json.dumps(FAMILIES)};',
                  (KIT / 'reader.js').read_text(encoding='utf-8'), '</script></div></body></html>'])
    return ''.join(parts).encode('utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slug')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    page = render(args.slug)
    args.output.write_bytes(page)
    print(args.slug, len(page), 'bytes', hashlib.sha256(page).hexdigest())
