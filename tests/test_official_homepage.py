"""Check the redesign's original-destination and submission contracts."""
import json
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.ids = []
        self.forms = []
        self.inputs = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a':
            self.links.append(attrs)
        if tag == 'form':
            self.forms.append(attrs)
        if tag == 'input':
            self.inputs.append(attrs)


class OfficialHomepage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / 'prototype/index.html').read_text()
        cls.page = Page(cls.html)
        cls.manifest = json.loads((ROOT / 'docs/official-link-manifest.json').read_text())
        cls.destinations = {a['href'] for a in cls.page.links}

    def test_every_original_real_destination_is_preserved(self):
        self.assertFalse(set(self.manifest['originalDestinations']) - self.destinations)

    def test_original_pdf_destinations_and_titles_are_retained(self):
        from html import unescape
        for entries in self.manifest['lists'].values():
            for entry in entries:
                self.assertIn(entry['href'], self.destinations)
                self.assertIn(entry['title'], unescape(self.html))

    def test_search_uses_the_original_county_search(self):
        form = next(f for f in self.page.forms if f.get('id') == 'search-form')
        self.assertEqual(form['action'], 'https://kiambu.go.ke/')
        self.assertEqual(form['method'], 'get')
        self.assertTrue(any(x.get('name') == 's' and 'required' in x for x in self.page.inputs))

    def test_newsletter_uses_real_county_form(self):
        self.assertIn('https://kiambu.go.ke/#gf_2', self.destinations)
        self.assertFalse(any(x.get('type') == 'email' for x in self.page.inputs))

    def test_internal_navigation_has_unique_existing_targets(self):
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        for href in self.destinations:
            if href.startswith('#'):
                self.assertNotEqual(href, '#')
                self.assertIn(href[1:], self.page.ids)

    def test_fictional_content_is_removed(self):
        for old in ('Road maintenance supplier briefing', 'Community services assistant', 'sample-guide.pdf', 'Start a demo report'):
            self.assertNotIn(old, self.html)
        self.assertIn('Closing date not listed - check the PDF', self.html)


if __name__ == '__main__':
    unittest.main()
