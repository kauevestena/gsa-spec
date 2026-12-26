import hashlib
import json
import struct
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
F=json.loads((ROOT/"fixtures/original-octree-store/0.1.0/cases.json").read_text())
C=F["constants"]

class OctreeReference(unittest.TestCase):
    def test_capacities(self):
        self.assertEqual(tuple(C.values()),(4096,16,65536,268435456,48,250000))
        for case in F["chunk_cases"]:
            sizes=[min(C["chunk_capacity"],case["samples"]-i) for i in range(0,case["samples"],C["chunk_capacity"])]
            self.assertEqual(sizes,case["sizes"])
            self.assertEqual([n*C["sample_record_bytes"] for n in sizes],case["bytes"])
        for case in F["depth16_cases"]:
            primary=min(case["samples"],C["leaf_capacity"])
            rest=case["samples"]-primary
            pages=[min(C["leaf_capacity"],rest-i) for i in range(0,rest,C["leaf_capacity"])]
            self.assertEqual((primary,pages),(case["primary"],case["overflow_pages"]))

    def test_record_and_precision(self):
        rows=F["records"]
        blob=b"".join(struct.pack("<qddddfI",*r[:6],r[6]|r[7]<<16|int(r[8])<<24) for r in rows)
        self.assertEqual(blob.hex(),F["serialized_hex"])
        self.assertEqual(hashlib.sha256(blob).hexdigest(),F["sha256"])
        self.assertEqual(len(blob),len(rows)*48)
        tampered=bytes([blob[0]^255])+blob[1:]
        self.assertNotEqual(hashlib.sha256(tampered).hexdigest(),F["sha256"])
        for row,off in zip(rows,range(0,len(blob),48)):
            decoded=struct.unpack_from("<qddddfI",blob,off)
            self.assertEqual(decoded[:5],tuple(row[:5]))
        for box in F["scientific_box_cases"]:
            ids=[r[0] for r in rows if all(a<=x<=b for a,x,b in zip(box["min"],r[2:5],box["max"]))]
            self.assertEqual(ids,box["ids"])
        self.assertEqual(len(set(struct.pack("<f",r[2]) for r in rows)),1)

    def test_lru_and_visual(self):
        cache=F["cache_case"]; mru=[]; evictions=reloads=0; corrupt=set()
        sizes=cache["chunk_bytes"]
        for s in cache["steps"]:
            n=s["chunk"];action=s["action"]
            if action=="corrupt_evicted":
                self.assertNotIn(n,mru);corrupt.add(n)
            elif action=="query_corrupt":
                self.assertIn(n,corrupt);self.assertNotIn(n,mru)
            elif n in mru:
                mru.remove(n);mru.insert(0,n)
            else:
                if action=="query": reloads+=1
                while sum(sizes[k] for k in mru)+sizes[n]>cache["budget_bytes"]:
                    mru.pop();evictions+=1
                mru.insert(0,n)
            self.assertEqual((mru,sum(sizes[k] for k in mru),evictions,reloads),(s["mru"],s["resident_bytes"],s["evictions"],s["reloads"]))
        rev=F["revision_case"]
        self.assertEqual((rev["first_total"],rev["near_coincident_count"],rev["second_total"]),(26000,6000,100))
        self.assertEqual(rev["first_revision"]+1,rev["second_revision"])
        self.assertEqual(rev["invalidated_query_count"],0)
        for requested,expected in F["visual_budget_cases"]:
            self.assertEqual(min(requested,C["visual_max_points"]),expected)

if __name__=="__main__": unittest.main()
