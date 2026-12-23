"""Run from the project root with python -m unittest discover -s tests."""
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import app


class UploadTest(unittest.TestCase):
    def test_csv_survives_file_access_lock_and_failed_replacement(self):
        data = (Path(__file__).resolve().parents[1] / "examples" / "sample_sales.csv").read_bytes()
        upload = SimpleNamespace(name="sample's sales.csv", size=len(data), getvalue=lambda: data)
        with patch.object(app, "st", SimpleNamespace(session_state=SimpleNamespace(conn=None, temp_dir=None, upload_signature=None))):
            try:
                app.load_dataset(upload)
                conn = app.st.session_state.conn
                self.assertFalse(conn.execute("SELECT current_setting('enable_external_access')").fetchone()[0])
                self.assertEqual(conn.execute("SELECT count(*), sum(units) FROM uploaded_data").fetchone(), (30, 326))
                app.load_dataset(upload)
                self.assertIs(app.st.session_state.conn, conn)
                with self.assertRaises(ValueError):
                    app.load_dataset(SimpleNamespace(name="bad.xyz", size=1, getvalue=lambda: b"x"))
                self.assertIsNone(app.st.session_state.conn)
                self.assertIsNone(app.st.session_state.dataset)
                app.load_dataset(upload)
                self.assertEqual(app.st.session_state.tables, ["uploaded_data"])
                self.assertIsNotNone(app.st.session_state.conn)
            finally:
                app.cleanup_connection()
