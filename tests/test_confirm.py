import unittest

from core import confirm


class ConfirmationGateTests(unittest.TestCase):
    def setUp(self):
        # Keep tests isolated from the process-wide, single pending request.
        with confirm._lock:
            confirm._pending = None
        self.shown = []
        self.hidden = []
        confirm.bind(
            show=lambda title, detail: self.shown.append((title, detail)),
            hide=lambda: self.hidden.append(True),
        )

    def tearDown(self):
        confirm.resolve(False)
        confirm.bind(None, None)
        with confirm._lock:
            confirm._pending = None

    def test_second_request_does_not_replace_first(self):
        first = confirm.request(
            key="first",
            title="First action",
            detail="First detail",
            run=lambda: "first ran",
        )
        second = confirm.request(
            key="second",
            title="Second action",
            detail="Second detail",
            run=lambda: "second ran",
        )

        self.assertIn("CONFIRMATION_PENDING", first)
        self.assertIn("another action", second.lower())
        self.assertEqual(confirm.pending_title(), "First action")
        self.assertEqual(self.shown, [("First action", "First detail")])

    def test_headless_request_fails_closed(self):
        confirm.bind(None, None)
        result = confirm.request(
            key="headless",
            title="Sensitive action",
            detail="No UI",
            run=lambda: "must not run",
        )
        self.assertIn("interface is not available", result)
        self.assertEqual(confirm.pending_title(), "")


if __name__ == "__main__":
    unittest.main()
