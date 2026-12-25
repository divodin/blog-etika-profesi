# -*- coding: utf-8 -*-
"""Ekstrak artikel jurnal final (.docx) menjadi src/lib/content.json untuk blog Svelte.

Pemakaian:
    python scripts/extract_content.py [path/ke/artikel.docx]

Jika path tidak diberikan, skrip mencari file `Artikel Jurnal*.docx` di folder
induk proyek ini. Dokumen harus memakai gaya (style) dari template jurnal:
Judul Artikel, Judul Inggris, Penulis Artikel, Afiliasi, Email Artikel,
Judul Abstrak, Isi Abstrak, Kata Kunci, Heading 1-3, Isi Artikel,
Item Daftar, Judul Tabel, dan Referensi.

Dependensi: pip install python-docx
"""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'src' / 'lib' / 'content.json'

# Nilai yang tidak terbaca otomatis dari dokumen (sesuaikan bila artikel berubah).
DATE_ISO = '2026-12-25'
DATE_LABEL = '25 Desember 2026'
MONTH_LABEL = 'Desember 2026'
YEAR = 2026
BRAND = 'Etika Digital'
WPM = 200

# Tiga angka kunci yang dikutip langsung dari artikel (bagian Pendahuluan).
STATS = [
    {
        'value': '3,2', 'unit': 'juta',
        'label': 'warga Indonesia terlibat judi online',
        'note': 'Data PPATK dalam Oktavianiasih (2025)',
        'icon': 'users',
    },
    {
        'value': '~80', 'unit': '%',
        'label': 'di antaranya menghabiskan hingga Rp100.000,00 per hari',
        'note': 'Kelompok pengeluaran terbesar',
        'icon': 'trend',
    },
    {
        'value': '5.000', 'unit': 'rekening',
        'label': 'diblokir karena terindikasi transaksi judi online',
        'note': 'Per 15 Juni 2024',
        'icon': 'shield',
    },
]

# Format sitasi artikel (gaya APA, disesuaikan untuk blog).
CITATION = (
    'Syarifudin, R. (2026). Tanggung jawab etis profesional TI dan platform digital dalam menekan konten ilegal: '
    'Sintesis kajian pornografi, kesusilaan, dan promosi judi online. Etika Digital.'
)


def find_docx():
    if len(sys.argv) > 1:
        path = Path(sys.argv[1]).expanduser()
        if not path.is_file():
            raise SystemExit(f'File docx tidak ditemukan: {path}')
        return path
    env = os.environ.get('ARTICLE_DOCX')
    if env:
        path = Path(env).expanduser()
        if path.is_file():
            return path
        raise SystemExit(f'ARTICLE_DOCX menunjuk ke file yang tidak ada: {path}')
    matches = sorted(ROOT.parent.glob('Artikel Jurnal*.docx'))
    matches = [m for m in matches if not m.name.startswith('~$')]
    if not matches:
        raise SystemExit(
            'File docx tidak ditemukan. Jalankan: python scripts/extract_content.py "path/ke/artikel.docx"'
        )
    return matches[0]


def inline(runs, drop=0):
    """Ubah run docx menjadi HTML inline; buang `drop` karakter pertama."""
    out = []
    to_drop = drop
    for r in runs:
        text = r.text
        if to_drop > 0:
            if len(text) <= to_drop:
                to_drop -= len(text)
                continue
            text = text[to_drop:]
            to_drop = 0
        if not text:
            continue
        html = escape(text)
        if r.italic and r.bold:
            html = f'<strong><em>{html}</em></strong>'
        elif r.italic:
            html = f'<em>{html}</em>'
        elif r.bold:
            html = f'<strong>{html}</strong>'
        out.append(html)
    return ''.join(out).strip()


def plain(p):
    return p.text.replace('\u00a0', ' ').strip()


def count_words(html):
    return len(re.sub(r'<[^>]+>', '', html).split())


def slug_main(num):
    return {'1': 'pendahuluan', '2': 'metode-penelitian', '3': 'hasil-dan-pembahasan', '4': 'penutup'}[num]


def slug_sub(num):
    return 'bagian-' + num.replace('.', '-')


def build(docx_path):
    doc = Document(str(docx_path))
    P = doc.paragraphs

    def by_style(style):
        return [p for p in P if p.style.name == style]

    # ---------- Front matter ----------
    judul = by_style('Judul Artikel')[0]
    judul_en = by_style('Judul Inggris')[0]
    judul_plain = plain(judul)
    judul_main, judul_tail = judul_plain.split(': ', 1)

    meta = {
        'title': judul_plain,
        'titleHtml': inline(judul.runs),
        'titleMain': judul_main,
        'titleTail': judul_tail,
        'titleEn': plain(judul_en),
        'author': plain(by_style('Penulis Artikel')[0]),
        'affiliation': plain(by_style('Afiliasi')[0]),
        'email': plain(by_style('Email Artikel')[0]).replace('Email:', '').strip(),
        'dateISO': DATE_ISO,
        'dateLabel': DATE_LABEL,
        'monthLabel': MONTH_LABEL,
        'year': YEAR,
        'brand': BRAND,
        'keywords': {
            'id': [k.strip() for k in plain(by_style('Kata Kunci')[0]).replace('Kata kunci:', '').split(';')],
            'en': [k.strip() for k in plain(by_style('Kata Kunci')[1]).replace('Keywords:', '').split(';')],
        },
    }

    abstracts = by_style('Isi Abstrak')
    abstract = {
        'id': inline(abstracts[0].runs),
        'en': inline(abstracts[1].runs),
        'idWords': count_words(inline(abstracts[0].runs)),
        'enWords': count_words(inline(abstracts[1].runs)),
        'labels': {
            'id': {'tab': 'Abstrak', 'code': 'ID', 'keywords': 'Kata kunci'},
            'en': {'tab': 'Abstract', 'code': 'EN', 'keywords': 'Keywords'},
        },
    }

    # ---------- Body ----------
    blocks = []
    toc = [{'id': 'abstrak', 'number': '', 'title': 'Abstrak & Abstract', 'level': 1, 'kind': 'front'}]
    refs = []
    caption_text = ''
    pending_list = []

    def flush_list():
        nonlocal pending_list
        if pending_list:
            blocks.append({'type': 'ol', 'items': pending_list})
            pending_list = []

    # Indeks paragraf pertama bagian "1. Pendahuluan" (setelah front matter).
    start_idx = next(
        (i for i, p in enumerate(P) if p.style.name.startswith('Heading') and plain(p).startswith('1.')),
        0,
    )

    idx = -1
    for child in doc.element.body:
        tag = child.tag.split('}')[1]
        if tag == 'tbl':
            flush_list()
            t = Table(child, doc)
            rows = [[c.text.replace('\xa0', ' ').strip() for c in row.cells] for row in t.rows]
            blocks.append({
                'type': 'table',
                'id': 'tabel-1',
                'caption': caption_text,
                'head': rows[0],
                'rows': rows[1:],
            })
            continue
        if tag != 'p':
            continue
        idx += 1
        if idx < start_idx:
            continue
        p = Paragraph(child, doc)
        style = p.style.name
        text = plain(p)
        if style.startswith('Heading') and text == 'Daftar Pustaka':
            flush_list()
            continue
        if style.startswith('Heading'):
            flush_list()
            level = int(style.split()[-1])
            m = re.match(r'^(\d+(?:\.\d+)*)\.?\s+(.*)$', text)
            number, title = (m.group(1), m.group(2)) if m else ('', text)
            drop = len(text) - len(title)
            if level == 1 and number not in ('1', '2', '3', '4'):
                raise SystemExit(f'Heading 1 tak dikenal: {text!r}')
            hid = slug_main(number) if level == 1 else slug_sub(number)
            title_html = inline(p.runs, drop=drop)
            blocks.append({'type': f'h{level}', 'id': hid, 'number': number, 'title': title, 'html': title_html})
            toc.append({'id': hid, 'number': number, 'title': title, 'level': level, 'kind': 'section'})
        elif style == 'Isi Artikel':
            flush_list()
            blocks.append({'type': 'p', 'html': inline(p.runs)})
        elif style == 'Item Daftar':
            m = re.match(r'^\d+\.\s*\t?', text)
            pending_list.append(inline(p.runs, drop=len(m.group(0)) if m else 0))
        elif style == 'Judul Tabel':
            flush_list()
            caption_text = text
        elif style == 'Referensi':
            flush_list()
            refs.append({'html': inline(p.runs)})

    flush_list()

    # Tabel muncul setelah caption; kalau caption belum terbaca saat tabel diproses, ambil dari paragraf Judul Tabel.
    if any(b['type'] == 'table' and not b.get('caption') for b in blocks):
        cap = next((plain(p) for p in P if p.style.name == 'Judul Tabel'), '')
        for b in blocks:
            if b['type'] == 'table' and not b.get('caption'):
                b['caption'] = cap

    toc.append({'id': 'daftar-pustaka', 'number': '', 'title': 'Daftar Pustaka', 'level': 1, 'kind': 'back'})

    # Tandai paragraf pertama Pendahuluan sebagai drop cap.
    for i, b in enumerate(blocks):
        if b['type'] == 'h1' and b['id'] == 'pendahuluan':
            for nxt in blocks[i + 1:]:
                if nxt['type'] == 'p':
                    nxt['dropcap'] = True
                    break
                if nxt['type'].startswith('h'):
                    break
            break

    # ---------- Statistik ----------
    body_words = 0
    body_paras = 0
    for b in blocks:
        if b['type'] == 'p':
            body_words += count_words(b['html'])
            body_paras += 1
        elif b['type'] == 'ol':
            for it in b['items']:
                body_words += count_words(it)
        elif b['type'].startswith('h'):
            body_words += len(b['title'].split())

    meta.update({
        'readingMinutes': max(1, round(body_words / WPM)),
        'bodyWords': body_words,
        'paragraphCount': body_paras,
        'pageCount': 19,
        'refCount': len(refs),
        'headingCount': sum(1 for b in blocks if b['type'].startswith('h')),
    })

    return {
        'meta': meta,
        'abstract': abstract,
        'stats': STATS,
        'blocks': blocks,
        'toc': toc,
        'references': refs,
        'citation': CITATION,
    }


def main():
    docx_path = find_docx()
    data = build(docx_path)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    meta = data['meta']
    print('DOCX :', docx_path)
    print('OUT  :', OUT)
    print('meta :', {k: meta[k] for k in ('titleMain', 'readingMinutes', 'bodyWords', 'paragraphCount', 'refCount', 'headingCount')})
    print('abstrak kata:', data['abstract']['idWords'], '/', data['abstract']['enWords'])
    print('blocks:', len(data['blocks']), '| toc:', len(data['toc']), '| refs:', len(data['references']))
    print('jenis blok:', dict(Counter(b['type'] for b in data['blocks'])))


if __name__ == '__main__':
    main()
