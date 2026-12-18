"""Offline regression checks for uploaded and downloaded price files."""

import re
import unittest
from io import BytesIO, StringIO
from pathlib import Path

import pandas as pd
from app.data_io import (
    UnsupportedFileTypeError,
    dataframe_to_excel_bytes,
    read_price_file,
)
from app.strategy_logic import combine_strategy_signals


class DataIoTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame(
            {"Close": [1.5, 2.5]},
            index=pd.Index(["2024-01-01", "2024-01-02"], name="Date"),
        )

    def test_excel_download_contains_the_data(self):
        payload = dataframe_to_excel_bytes(self.data)
        self.assertGreater(len(payload), 0)
        restored = pd.read_excel(
            BytesIO(payload), sheet_name="Data", index_col="Date"
        )
        self.assertEqual(restored["Close"].tolist(), [1.5, 2.5])

    def test_reads_csv_by_extension(self):
        file = StringIO("Date,Close\n2024-01-01,1.5\n")
        result = read_price_file(file, "AAPL.CSV")
        self.assertEqual(result.loc["2024-01-01", "Close"], 1.5)

    def test_reads_xlsx_by_extension(self):
        file = BytesIO(dataframe_to_excel_bytes(self.data))
        result = read_price_file(file, "AAPL-data.xlsx")
        self.assertEqual(result["Close"].tolist(), [1.5, 2.5])

    def test_rejects_unsupported_extensions(self):
        for name in ("AAPL.xlx", "AAPL.txt", "AAPL"):
            with self.subTest(name=name):
                with self.assertRaises(UnsupportedFileTypeError):
                    read_price_file(BytesIO(b""), name)

    def test_offline_csv_import_and_strategy_replay(self):
        csv_text = (
            "Date,Close\n"
            "2024-01-01,100.0\n"
            "2024-01-02,102.0\n"
            "2024-01-03,101.0\n"
            "2024-01-04,105.0\n"
        )
        prices = read_price_file(StringIO(csv_text), "SYNTH.csv")
        deltas = prices["Close"].diff().fillna(0.0)
        s1 = pd.DataFrame(
            {"Signals": [1 if d > 0 else (2 if d < 0 else 0) for d in deltas]},
            index=prices.index,
        )
        s2 = pd.DataFrame(
            {"Signals": [0, 1, 2, 1]},
            index=prices.index,
        )
        combined = combine_strategy_signals([s1, s2], "S1 and S2")
        self.assertEqual(combined["Signals"].tolist(), [0, 1, 2, 1])
        returns = prices["Close"].pct_change().fillna(0.0)
        position = combined["Signals"].replace({1: 1, 2: 0}).shift(1).fillna(0)
        equity = float((1.0 + returns * position).prod())
        self.assertGreater(equity, 0.98)


class DependencyInventoryTests(unittest.TestCase):
    @staticmethod
    def _locked_versions():
        lock_text = (Path(__file__).parents[1] / "poetry.lock").read_text(
            encoding="utf-8"
        )
        return {
            match.group(1).lower(): match.group(2)
            for match in re.finditer(
                r'\[\[package\]\]\nname = "([^"]+)"\nversion = "([^"]+)"',
                lock_text,
            )
        }

    @staticmethod
    def _version_tuple(version_str):
        return tuple(int(part) for part in re.findall(r"\d+", version_str)[:3])

    def test_dependency_lock_clears_all_critical_floors(self):
        locked = self._locked_versions()
        minimums = {
            "pillow": (13, 0, 0),
            "certifi": (2026, 10, 18),
            "pyarrow": (14, 0, 1),
            "gitpython": (3, 1, 59),
        }
        for pkg, floor in minimums.items():
            if pkg in locked:
                self.assertGreaterEqual(
                    self._version_tuple(locked[pkg]),
                    floor,
                    f"{pkg} {locked[pkg]} is below patched floor {floor}",
                )


if __name__ == "__main__":
    unittest.main()
