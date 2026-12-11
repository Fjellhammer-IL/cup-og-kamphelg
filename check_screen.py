"""Lag en frakoblet nettlesertest av den ferdige kampplakaten."""
import argparse
import json
import re
from pathlib import Path


def legacy_css(css):
    # Databilder inneholder semikolon og må holdes utenfor deklarasjonsfilteret.
    urls = []

    def protect(match):
        urls.append(match[0])
        return f'url(asset{len(urls) - 1})'

    def supported(match):
        prop, value = match[1], match[2]
        unsupported = {'gap', 'column-gap', 'row-gap', 'inset', 'aspect-ratio',
                       'background-blend-mode'}
        if prop in unsupported or prop.startswith('--') or re.search(r'\b(min|max|clamp|var)\(', value):
            return ''
        return match[0]

    css = re.sub(r'url\("[^"]*"\)', protect, css)
    css = re.sub(r'([\w-]+)\s*:\s*([^;{}]*)(;|(?=\}))', supported, css)
    return re.sub(r'url\(asset(\d+)\)', lambda m: urls[int(m[1])], css)


def fixture(html, limited):
    if limited:
        html = re.sub(r'(<style>)(.*?)(</style>)',
                      lambda m: m[1] + legacy_css(m[2]) + m[3], html, flags=re.S)
    # Den godkjente kampuken holdes fast i testen, også etter kampen.
    return html.replace('<head>', '''<head><meta http-equiv="Content-Security-Policy"
        content="connect-src 'none'; img-src data:; font-src data:; script-src 'unsafe-inline'; style-src 'unsafe-inline'">
        <script>
        Date.now=function(){return Date.UTC(2026,11,11,12)};
        Object.defineProperty(window,'localStorage',{value:{getItem:function(){return null},setItem:function(){}}});
        </script>''')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('poster', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    html = args.poster.read_text()
    cases = [fixture(html, False), fixture(html, True)]
    template = Path(__file__).with_name('screen_check_template.html').read_text()
    args.output.write_text(template.replace('/* BUNDLED_POSTERS */ null',
                                            json.dumps(cases).replace('<', r'\u003c')))
