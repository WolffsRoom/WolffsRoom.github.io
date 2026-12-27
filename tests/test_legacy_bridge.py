from pathlib import Path
import sys, tempfile, unittest, json
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from store import write_legacy_bridge

class LegacyBridgeTests(unittest.TestCase):
    def test_real_catalog_bytes_and_nested_artwork_are_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            names = ('store.json', 'store-v1.json', 'store-v115.json', 'store-v134.json')
            for name in names:
                (root / name).write_bytes(json.dumps({'app': {'versao': '1.3.36'}, 'posts': [{'slug': 'test', 'capa': 'store/test/image.webp'}]}).encode())
            image = root / 'store/test/image.webp'
            image.parent.mkdir(parents=True)
            image.write_bytes(b'hashed-artwork-fixture')
            write_legacy_bridge(root)
            for name in names:
                self.assertEqual((root / name).read_bytes(), (root / 'WolffsRoomSite' / name).read_bytes())
                self.assertEqual(json.loads((root / 'WolffsRoomSite' / name).read_bytes())['app']['versao'], '1.3.36')
            self.assertEqual((root / 'WolffsRoomSite/store/test/image.webp').read_bytes(), image.read_bytes())
            self.assertFalse((root / 'WolffsRoomSite/WolffsRoomSite').exists())
            (root / 'store-v134.json').write_bytes(b'{"app":{"versao":"1.3.37"}}')
            write_legacy_bridge(root)
            self.assertEqual((root / 'store-v134.json').read_bytes(), (root / 'WolffsRoomSite/store-v134.json').read_bytes())
