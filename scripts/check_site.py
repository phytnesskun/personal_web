"""Check generated routes, metadata and local resources without third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import json
import hashlib
import re


root = Path(__file__).resolve().parents[1]
dist = root / 'dist'
data = json.loads((dist / 'assets/content.json').read_text(encoding='utf-8-sig'))
origin = 'https://bingkun.me'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.links = []
        self.ids = set()
        self.canonical = []
        self.alternates = {}
        self.language = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, f'Duplicate ID in {self.path}: {attrs["id"]}'
            self.ids.add(attrs['id'])
        if tag == 'html':
            self.language = attrs.get('lang')
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical.append(attrs['href'])
        if tag == 'link' and attrs.get('rel') == 'alternate':
            self.alternates[attrs['hreflang']] = attrs['href']
        for name in ('src', 'href'):
            if attrs.get(name):
                self.links.append(attrs[name])


pages = {}
for path in sorted(dist.rglob('*.html')):
    relative = path.relative_to(dist).as_posix()
    parser = Page(relative)
    parser.feed(path.read_text(encoding='utf-8-sig'))
    pages[relative] = parser

checked = 0
for relative, page in pages.items():
    for link in page.links:
        url = urlsplit(urljoin('/' + relative, link))
        assert url.scheme != 'file', f'Local file URL in {relative}'
        assert url.hostname not in {'localhost', '127.0.0.1'}, f'Preview URL in {relative}'
        if url.scheme or url.netloc:
            continue
        target = dist / unquote(url.path).lstrip('/')
        assert target.resolve().is_relative_to(dist.resolve()), f'Escaping path: {link}'
        if target.is_dir():
            target /= 'index.html'
        assert target.is_file(), f'Missing resource from {relative}: {link}'
        if url.fragment and target.suffix == '.html':
            target_page = pages[target.relative_to(dist).as_posix()]
            assert unquote(url.fragment) in target_page.ids, f'Missing anchor from {relative}: {link}'
        checked += 1

ids = [project['id'] for project in data['zh']['projects']]
assert len(ids) == len(set(ids)), 'Duplicate project IDs'
assert ids == [project['id'] for project in data['en']['projects']], 'Language route mismatch'
assert [p['category'] for p in data['zh']['projects']] == [p['category'] for p in data['en']['projects']], 'Category language mismatch'
assert not re.search(r'/(?:Users|Volumes)/|file://|localhost|127\.0\.0\.1', json.dumps(data)), 'Private path in public content'
routes = ['', 'about', 'research', 'teaching', 'projects'] + ['projects/' + item for item in ids]
for language in ('zh', 'en'):
    portfolio = data[language]['portfolio']
    categories = [category['id'] for category in portfolio['categories']]
    assert categories == ['learning', 'film', 'stories'], 'Portfolio categories mismatch'
    featured = portfolio['featuredIds']
    assert len(featured) == len(set(featured)) == 6, 'Expected six distinct featured projects'
    assert set(featured) == {p['id'] for p in data[language]['projects'] if p.get('highlight')}
    assert featured == data['zh']['portfolio']['featuredIds'], 'Featured language mismatch'
    assert {p['category'] for p in data[language]['projects']} == set(categories)
    for route in routes:
        relative = f'{language}/{route + "/" if route else ""}index.html'
        page = pages[relative]
        assert page.language == ('zh-CN' if language == 'zh' else 'en'), relative
        assert page.canonical == [origin + '/' + language + '/' + (route + '/' if route else '')], relative
        for code, hreflang in [('zh', 'zh-CN'), ('en', 'en'), ('zh', 'x-default')]:
            expected = origin + '/' + code + '/' + (route + '/' if route else '')
            assert page.alternates.get(hreflang) == expected, relative
    for project in data[language]['projects']:
        for field in ('title', 'kicker', 'summary', 'story', 'features'):
            assert project[field], (language, project['id'], field)
        if project['id'] in featured:
            assert project['status'] and project.get('cover'), project['id']
        if project.get('url'):
            url = urlsplit(project['url'])
            assert url.scheme in ('', 'https', 'http'), project['id']
            assert url.hostname not in {'localhost', '127.0.0.1'}, project['id']
            if not url.scheme and not url.netloc:
                target = dist / unquote(url.path).lstrip('/')
                assert (target / 'index.html' if target.is_dir() else target).is_file(), project['id']
        if project.get('cover'):
            assert (dist / 'assets' / project['cover']['file']).is_file(), project['id']
        for image in project.get('case', {}).get('images', []):
            assert (dist / 'assets' / image[0]).is_file(), (project['id'], image[0])
        if project.get('case'):
            case = project['case']
            assert case['steps'] and all(len(step) == 2 and all(step) for step in case['steps']), project['id']
        for resource in project.get('downloads', []):
            pdf = dist / resource['url'].lstrip('/')
            assert pdf.read_bytes().startswith(b'%PDF-'), resource['url']
    for lesson in data[language]['physicsHub']['lessons']:
        assert (dist / 'assets' / f'lab-{lesson["id"]}.svg').is_file(), lesson['id']
        if lesson.get('available') is False:
            assert lesson['status'], lesson['id']

lab = dist / 'lab/resistance'
release = json.loads((lab / 'release.json').read_text(encoding='utf-8'))
assert release['base'] == '/lab/resistance/'
for name, digest in release['sha256'].items():
    path = lab / name
    assert path.resolve().is_relative_to(lab.resolve()), name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, f'Lab release drift: {name}'
for language in ('zh', 'en'):
    project = next(p for p in data[language]['projects'] if p['id'] == 'virtual-lab')
    assert project['url'] == f'/lab/resistance/?lang={language}'

print(f'PASS: {len(pages)} HTML files, {len(routes) * 2} localized routes, '
      f'{checked} local references, metadata and lesson resources.')
