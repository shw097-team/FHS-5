from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent))

from plp_generic.bridge import (  # noqa: E402
    compare_context,
    explain_slice,
    inspect_package,
    render_agent_context,
)
from plp_generic.clause import build_index, explain  # noqa: E402
from plp_generic.consumer import _block  # noqa: E402
from plp_generic.errors import PlpError  # noqa: E402
from plp_generic.guide import (  # noqa: E402
    compare_material,
    receive_package,
    render_thin,
    select_advice,
    verify_periods,
)
from plp_generic.pack import load_pack  # noqa: E402
from plp_generic.strict import safe_join, strict_json_bytes  # noqa: E402

Z1 = Path(
    r"C:\Projects\Agent_Workspace\FHS-5_Workspace"
    r"\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W1_NATIVE_FIRST"
)
Z2 = Path(
    r"C:\Projects\Agent_Workspace\FHS-5_Workspace"
    r"\FHS-5_PLP_W0-W2_第三代Native-first_執行控制包_FINAL\01_BODY\FHS-5_PLP_W2_NATIVE_FIRST"
)
Z1_SHA = "f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc"
Z2_SHA = "7bdc4a0acb497944450d89a2c347d26ca4ac8593f6ee47ac229215a80ff227e0"


class PackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.z1 = load_pack(Z1, Z1_SHA)
        cls.z2 = load_pack(Z2, Z2_SHA)
        cls.i1 = build_index(cls.z1)

    def test_two_packs_distinct(self):
        self.assertNotEqual(self.z1.manifest_sha256, self.z2.manifest_sha256)
        self.assertNotEqual(self.z1.subject, self.z2.subject)

    def test_wrong_manifest_rejected(self):
        with self.assertRaises(PlpError) as cm:
            load_pack(Z1, "0" * 64)
        self.assertEqual(cm.exception.token, "SOURCE_INTEGRITY_FAILED")

    def test_strict_json_duplicate(self):
        with self.assertRaises(PlpError) as cm:
            strict_json_bytes(b'{"a":1,"a":2}')
        self.assertEqual(cm.exception.token, "STRICT_JSON_REJECT")

    def test_path_escape(self):
        for rel in (r"..\x", r"\\server\share\x", "a:stream"):
            with self.assertRaises(PlpError) as cm:
                safe_join(Z1, rel)
            self.assertEqual(cm.exception.token, "PATH_OUTSIDE_ROOT")

    def test_clause_6_3_has_exceptions(self):
        ex = explain(self.i1, "6.3")
        self.assertGreater(len(ex["exceptions"]), 0)
        self.assertGreater(len(ex["neg"]), 0)

    def test_api_01_has_neg_and_span(self):
        ex = explain(self.i1, "W1-API-01")
        self.assertTrue(ex["occurrences"])
        self.assertTrue(ex["spans"])
        self.assertGreater(len(ex["neg"]), 0)

    def test_inspect_and_render(self):
        ins = inspect_package(self.z1)
        self.assertEqual(len(ins["source_refs"]), 5)
        sl = explain_slice(self.z1, self.i1, "TQAEP", ["case"])
        ctx = render_agent_context(self.z1, sl)
        self.assertGreater(ctx["untrusted_markers"], 0)
        self.assertEqual(len(ctx["context_sha256"]), 64)

    def test_compare_cross_subject_rejected(self):
        a = explain_slice(self.z1, self.i1, "PI", ["section"])
        b = explain_slice(self.z2, build_index(self.z2), "PI", ["section"])
        with self.assertRaises(PlpError) as cm:
            compare_context(a, b)
        self.assertEqual(cm.exception.token, "COMPARE_CROSS_SUBJECT_DENY")

    def test_guide_park_and_delta(self):
        ctx = receive_package(self.z1)
        adv = select_advice(ctx, {"permission_state": "NONE_GRANTED"})
        thin = render_thin("PACKAGE_FIRST", ctx, adv)
        self.assertFalse(thin["work_order_issued"])
        a = dict(ctx, period_id="A")
        b = dict(ctx, period_id="B")
        self.assertEqual(
            compare_material(a, b, original_verifier=verify_periods)["decision"],
            "PARK_NO_DELTA",
        )
        c = json.loads(json.dumps(b))
        c["period_id"] = "C"
        c["keys"]["world_raw_sha"] = "0" * 64
        self.assertEqual(
            compare_material(a, c, original_verifier=verify_periods)["decision"],
            "NEW_MATERIAL_EVIDENCE",
        )

    def test_guide_no_verifier(self):
        ctx = receive_package(self.z1)
        a = dict(ctx, period_id="A")
        b = dict(ctx, period_id="B")
        with self.assertRaises(PlpError) as cm:
            compare_material(a, b, original_verifier=None)
        self.assertEqual(cm.exception.token, "DELTA_UNVERIFIED")

    def test_consumer_block(self):
        ctx = render_agent_context(
            self.z1, explain_slice(self.z1, self.i1, "TQAEP", ["case"])
        )
        block = _block(ctx["context_utf8"], "W1-API-01")
        self.assertIn("W1-API-01", block)


if __name__ == "__main__":
    unittest.main()
