"""Explicit data roots and archive checksums survive every app catalog."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import build
import store

SLUG = 'pizza-tower-peppinos-xmas-break-plus'
DIGEST = '5747eb5bf674e951cb125e10bf8c42facab6ae77204c44e8280a2036e765bbf3'
BASE = 'https://github.com/WolffsRoom/PizzaTowerXmasBreakVita/releases/download/v0.18/'


class DataRootTests(unittest.TestCase):
    def test_ptxmas_catalogs(self):
        post = build.load_post(SLUG)
        release = {'tag_name': 'v0.18', 'assets': [
            {'name': 'PizzaTowerXmasPlus-v0.19.vpk', 'browser_download_url': BASE+'PizzaTowerXmasPlus-v0.19.vpk', 'size': 1946991},
            {'name': 'ptxmas.zip', 'browser_download_url': BASE+'ptxmas.zip', 'size': 82843911},
        ]}
        with tempfile.TemporaryDirectory() as out, patch.object(store, 'app_release', return_value=None), patch.object(store, '_api', return_value=release):
            store.write_store({SLUG:post}, [SLUG], SLUG, build.GROUPS, out)
            catalogs = sorted(Path(out).glob('store*.json'))
            self.assertEqual(len(catalogs), 6)
            for f in catalogs:
                downloads = json.loads(f.read_text(encoding='utf-8'))['posts'][0]['downloads']
                with self.subTest(catalog=f.name):
                    self.assertEqual(len(downloads), 2)
                    self.assertEqual(downloads[1]['tipo'], 'dados')
                    self.assertEqual(downloads[1]['pasta_dados'], 'ptxmas')
                    self.assertEqual(downloads[1]['sha256'], DIGEST)
                    self.assertEqual(downloads[1]['versao'], '0.19')
                    self.assertNotIn('pasta_dados', downloads[0])

    def test_reject_unsafe_paths_and_bad_hashes(self):
        base = {'tipo':'dados', 'url':'https://example.com/test.zip'}
        for root in ('../ptxmas', 'ux0:data/ptxmas', 'data/ptxmas', 'tai', '.hidden'):
            with self.subTest(root=root), self.assertRaises(build.PostError):
                build.parse_downloads([dict(base, pasta_dados=root)])
        with self.assertRaises(build.PostError):
            build.parse_downloads([dict(base, sha256='123')])

    def test_old_downloads_without_metadata_stay_unchanged(self):
        data = build.parse_downloads([{'tipo':'dados','url':'https://example.com/data.zip'}])[0]
        resolved = store.resolve_download(data, [])
        self.assertNotIn('pasta_dados', resolved)
        self.assertNotIn('sha256', resolved)


if __name__ == '__main__':
    unittest.main()
