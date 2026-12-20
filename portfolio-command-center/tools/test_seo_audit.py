import unittest
from email.message import Message
from unittest.mock import patch
from urllib.error import HTTPError

import seo_audit

URL = 'https://example.com/'


def response(html, content_type='text/html; charset=utf-8', robots=None):
    headers = Message()
    headers['Content-Type'] = content_type
    if robots is not None:
        headers['X-Robots-Tag'] = robots
    return 200, URL, headers, html.encode('utf-8')


class AuditTests(unittest.TestCase):
    def check_page(self, html, **kwargs):
        with patch.object(seo_audit, 'fetch', return_value=response(html, **kwargs)):
            return seo_audit.audit(URL)

    def test_complete_page(self):
        result = self.check_page('''<title>Example &amp; Co</title>
            <meta name="description" content="Example description">
            <link rel="canonical" href="https://example.com/">
            <h1>Heading</h1><img src="a.png" alt=""><script type="application/ld+json">{}</script>''')
        self.assertEqual(result['state'], 'analyzed')
        self.assertEqual(result['title'], 'Example & Co')
        self.assertEqual(result['review_flags'], [])
        self.assertEqual(result['jsonld_blocks'], 1)

    def test_missing_fields(self):
        result = self.check_page('<h1>A</h1><h1>B</h1><img src="a.png">')
        self.assertEqual(set(result['review_flags']), {'missing_title', 'missing_description',
            'canonical_count_not_one', 'h1_count_not_one', 'missing_image_alt'})

    def test_noindex_meta_and_header(self):
        for html, header in [('<meta name="robots" content="NOINDEX, follow">', None), ('', 'noindex')]:
            with self.subTest(html=html, header=header):
                self.assertIn('noindex_signal', self.check_page(html, robots=header)['review_flags'])

    def test_valueless_attributes(self):
        result = self.check_page('<meta name="robots" content><link rel><img alt>')
        self.assertEqual(result['state'], 'analyzed')
        self.assertNotIn('noindex_signal', result['review_flags'])

    def test_unknown_charset(self):
        result = self.check_page('<title>Example</title>', content_type='text/html; charset=invalid-encoding')
        self.assertEqual(result['state'], 'analyzed')
        self.assertEqual(result['title'], 'Example')

    def test_non_html(self):
        result = self.check_page('PDF', content_type='application/pdf')
        self.assertEqual(result['state'], 'not_analyzed')
        self.assertNotIn('review_flags', result)

    def test_oversized(self):
        self.assertEqual(self.check_page('x' * 2000001)['state'], 'not_analyzed')

    def test_http_error_status(self):
        with patch.object(seo_audit, 'fetch', side_effect=HTTPError(URL, 404, 'Not Found', {}, None)):
            result = seo_audit.audit(URL)
        self.assertEqual(result['state'], 'unavailable')
        self.assertEqual(result['status'], 404)

    def test_network_error(self):
        with patch.object(seo_audit, 'fetch', side_effect=TimeoutError('timeout')):
            result = seo_audit.audit(URL)
        self.assertEqual(result['state'], 'unavailable')
        self.assertNotIn('review_flags', result)


if __name__ == '__main__':
    unittest.main()
