"""audit-changed-modules must treat deeply nested JSON as unreadable.

``json.loads`` raises ``RecursionError`` (not ``ValueError``) on a
deeply nested document. ``recorded_source_hash`` already returns
``None`` for every other unreadable trace, and the axiom sweep
already treats a missing or malformed report as certifying nothing;
a nested trace or report crashed both with a traceback instead.
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS_DIR))
SPEC = importlib.util.spec_from_file_location(
    "audit_changed_modules", SCRIPTS_DIR / "audit-changed-modules.py")
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)

NESTED = "[" * 10000 + "]" * 10000


class NestedJsonTest(unittest.TestCase):
    def test_deeply_nested_trace_records_no_hash(self):
        with tempfile.TemporaryDirectory() as d:
            trace = Path(d) / "trace.json"
            trace.write_text(NESTED, encoding="utf-8")
            self.assertIsNone(
                audit.recorded_source_hash(trace, "ArkLib/Foo.lean"))

    def test_readable_trace_still_records_no_hash_without_inputs(self):
        with tempfile.TemporaryDirectory() as d:
            trace = Path(d) / "trace.json"
            trace.write_text('{"inputs": []}', encoding="utf-8")
            self.assertIsNone(
                audit.recorded_source_hash(trace, "ArkLib/Foo.lean"))


if __name__ == "__main__":
    unittest.main()
