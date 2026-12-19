import copy
import json
import unittest
from pathlib import Path
from answer import answer

EVIDENCE = json.loads(Path(__file__).with_name("search-results.json").read_text())

class Answers(unittest.TestCase):
    def test_balances(self):
        self.assertEqual(answer("balance", EVIDENCE)["value"], {"FL-A-17":"0.00","FL-B-29":"350.00"})

    def test_unapplied(self):
        self.assertEqual(answer("unapplied", EVIDENCE)["value"], {"BK-2_unapplied":"500.00","invoice_assignment":None})

    def test_missing_remittance(self):
        self.assertEqual(answer("balance",{k:v for k,v in EVIDENCE.items() if k != "remittance"})["status"],"unknown")

    def test_trace_mismatch(self):
        evidence = copy.deepcopy(EVIDENCE)
        evidence["matched_posting"]["hit"]["excerpt"] = evidence["matched_posting"]["hit"]["excerpt"].replace("FROST-TR1", "OTHER")
        self.assertEqual(answer("balance",evidence)["status"],"unknown")

    def test_unknown_refund(self):
        self.assertEqual(answer("refund",EVIDENCE)["status"],"unknown")
