import importlib
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path
from adamson_ibt import Proposal, resolve, IF, BUT
from adamson_ibt._reference import Tests as ReferenceTests
from adamson_ibt.licensing import quote
from adamson_ibt.review import make_request, digest, review_gate


class DistributionTests(unittest.TestCase):
    def test_selected_examples(self):
        catalog = json.loads((Path(__file__).resolve().parents[1] /
                              "examples/catalog.json").read_text())
        self.assertEqual(len(catalog), 26)
        for entry in catalog:
            with self.subTest(example=entry["id"]):
                fn = importlib.import_module(entry["module"]).demo
                self.assertEqual(fn(), fn())

    def test_invalid_predicate(self):
        with self.assertRaises(ValueError):
            IF(Proposal("a", 1), 1)
        with self.assertRaises(ValueError):
            BUT(Proposal("a", 1), "false")

    def test_free(self):
        for purpose in ("student", "independent_noncommercial_research"):
            self.assertEqual(quote(people=1, seats=1, purpose=purpose)["annual_fee"], 0)
        with self.assertRaises(ValueError):
            quote(people=10, seats=1, purpose="student")

    def test_sizes(self):
        for n, rate in [(1,499),(2,750),(10,750),(11,1500),(50,1500),
                        (51,2500),(250,2500),(251,3500),(1000,3500),(1001,5000)]:
            self.assertEqual(quote(people=n,seats=1)["annual_fee"], rate)

    def test_minimum(self):
        self.assertEqual(quote(people=2000,seats=20,sector="government",
                         deployment="human_approval")["annual_fee"],100000)
        self.assertEqual(quote(people=500,seats=30,sector="advanced_ai",
                         deployment="foundation_model")["annual_fee"],500000)
        self.assertEqual(quote(people=500,seats=100,sector="advanced_ai",
                         deployment="foundation_model")["annual_fee"],1000000)

    def test_negotiated(self):
        for sector in ("global_ai","whole_government"):
            self.assertIsNone(quote(people=100,seats=1,sector=sector)["annual_fee"])
        self.assertEqual(quote(people=10,seats=2,deployment="redistribution")["status"],"NEGOTIATED")

    def test_no_grant(self):
        self.assertIs(quote(people=1,seats=1)["licence_granted"],False)

    def test_invalid_seats(self):
        for people,seats in [(1,2),(0,0),(2,0),(True,1),(2,1.5)]:
            with self.assertRaises(ValueError):
                quote(people=people,seats=seats)

    def test_review(self):
        request = make_request(0, Proposal("x",1), allowed=("x",),
            phase="evaluate",version="p",proposer="A",
            analysis={"analyst":"B","complete":True,"evidence":["fixture"],
                      "risks":[],"mitigations":[]})
        approval = {"reviewer":"C","identity_verified":True,
                    "request_digest":digest(request),"approve":True,
                    "expires_at":"2027-01-01T00:00:00+00:00"}
        now = datetime(2026,12,14,tzinfo=timezone.utc)
        def evaluate(a, policy="p"):
            return review_gate(request,a,current_policy=policy,now=now)
        self.assertEqual(evaluate(approval),"ADMIT_FOR_HOST_REVIEW")
        self.assertEqual(evaluate(None),"HOLD")
        self.assertEqual(evaluate(dict(approval,reviewer="A")),"HOLD")
        self.assertEqual(evaluate(dict(approval,reviewer="B")),"HOLD")
        self.assertEqual(evaluate(dict(approval,request_digest="bad")),"HOLD")
        self.assertEqual(evaluate(dict(approval,identity_verified=False)),"HOLD")
        self.assertEqual(evaluate(dict(approval,approve=False)),"BLOCK")
        self.assertEqual(evaluate(dict(approval,expires_at="2026-12-14T00:00:00+00:00")),"HOLD")
        self.assertEqual(evaluate(approval,"p2"),"HOLD")

    def test_review_independent(self):
        with self.assertRaises(ValueError):
            make_request(0,Proposal("x",1),allowed=("x",),phase="evaluate",
                         version="p",proposer="A",analysis={"analyst":"A","complete":True,
                         "evidence":["fixture"],"risks":[],"mitigations":[]})


if __name__ == "__main__":
    unittest.main()
