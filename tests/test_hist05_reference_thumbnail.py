import hashlib
import json
import math
import unittest
from pathlib import Path

FIXTURE=Path(__file__).resolve().parents[1]/"fixtures/hist-05-reference-thumbnail/0.1.0/cases.json"


def raster(case):
    width,height=256,144
    iw,ih=case["image_width"],case["image_height"]
    rgb=bytearray()
    for y in range(height):
        color=(135,185,230) if y<height//2 else (64,68,72)
        for _ in range(width):
            rgb.extend(color)
    for a,b,c,d in case["bounds_px"]:
        xs=range(max(0,min(width-1,math.floor(a*width/iw))),
                 max(0,min(width-1,math.ceil(c*width/iw)))+1)
        ys=range(max(0,min(height-1,math.floor(b*height/ih))),
                 max(0,min(height-1,math.ceil(d*height/ih)))+1)
        for y in ys:
            for x in xs:
                off=(y*width+x)*3
                rgb[off:off+3]=bytes((110,165,130))
    return bytes(rgb)


class ReferenceThumbnailTest(unittest.TestCase):
    def test_original_synthetic_daylight(self):
        f=json.loads(FIXTURE.read_text())
        self.assertEqual((f["width"],f["height"],f["format"]),(256,144,"rgb8"))
        self.assertEqual(len(f["cases"]),5)
        for case in f["cases"]:
            with self.subTest(case=case["id"]):
                data=raster(case)
                self.assertEqual(len(data),110592)
                count=sum(data[i:i+3]==bytes((110,165,130)) for i in range(0,len(data),3))
                self.assertEqual(count,case["expected"]["box_pixel_count"])
                self.assertEqual(hashlib.sha256(data).hexdigest(),case["expected"]["sha256"])

    def test_horizon_and_clamp(self):
        cases={r["id"]:r for r in json.loads(FIXTURE.read_text())["cases"]}
        data=raster(cases["empty-car"])
        self.assertEqual(data[71*256*3:71*256*3+3],bytes((135,185,230)))
        self.assertEqual(data[72*256*3:72*256*3+3],bytes((64,68,72)))
        edge=raster(cases["right-bottom-clamp"])
        self.assertEqual(edge[-3:],bytes((110,165,130)))
        self.assertEqual(edge[:-3],data[:-3])
