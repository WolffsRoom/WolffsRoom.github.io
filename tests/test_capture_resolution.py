from pathlib import Path
import sys,tempfile,json,datetime,unittest
from unittest.mock import patch
from PIL import Image,ImageChops
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'));import store
class CaptureResolutionTests(unittest.TestCase):
 def render(self,size):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);p=Path(self.tmp.name)
  image=Image.new('RGBA',size,(20,40,60,255));image.putpixel((0,0),(255,0,0,255));image.save(p/'shot.png')
  post={'cat':'ports','group':'Test','date':datetime.date(2026,12,24),'updated':None,'en':None,'pixel':False,'progress':0,'cover':None,'shots':['shot.png'],'folder':str(p),'video':None,'video_file':None,'trophies':False,'author':'','author_url':'','news_kind':'','downloads':[],'links':[],'sources':[]}
  with patch.object(store,'_texts',return_value={}),patch.object(store,'app_release',return_value=None),patch.object(store,'github_total_downloads',return_value=None):store.write_store({'test':post},['test'],'test',['Test'],str(p/'out'))
  item=json.loads((p/'out/store-v115.json').read_text('utf8'))['posts'][0]
  return image,Image.open(p/'out'/item['capturas'][0]),Image.open(p/'out'/item['capturas_hd'][0])
 def test_native_vita_screenshot_keeps_its_pixels(self):
  original,thumb,full=self.render((960,544));self.addCleanup(thumb.close);self.addCleanup(full.close)
  self.assertEqual(thumb.size,(480,270));self.assertEqual(full.size,(960,544));self.assertIsNone(ImageChops.difference(original,full.convert('RGBA')).getbbox())
 def test_small_capture_is_not_upscaled_or_letterboxed(self):
  _,thumb,full=self.render((320,240));self.addCleanup(thumb.close);self.addCleanup(full.close);self.assertEqual(full.size,(320,240))
 def test_large_capture_is_limited_to_screen_without_distortion(self):
  _,thumb,full=self.render((1920,1080));self.addCleanup(thumb.close);self.addCleanup(full.close);self.assertEqual(full.size,(960,540))
 def test_portrait_capture_keeps_its_aspect(self):
  _,thumb,full=self.render((1080,1920));self.addCleanup(thumb.close);self.addCleanup(full.close);self.assertEqual(full.size,(306,544))
