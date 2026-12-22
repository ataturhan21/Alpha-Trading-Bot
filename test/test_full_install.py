"""Checks that need every locked package. They are skipped in the light offline job."""

import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
try:
    import create_backtest
    import create_strategy
except (ImportError, OSError) as error:
    raise unittest.SkipTest(f"full install missing: {error}")


class FullInstallTests(unittest.TestCase):
    def setUp(self):
        random = np.random.default_rng(1)
        close = 100 + np.cumsum(random.normal(0, 1, 200))
        self.data = pd.DataFrame(
            {"Close": close, "Label": random.integers(1, 3, 200)},
            index=pd.bdate_range("2024-01-01", periods=200),
        )

    def test_every_learning_strategy_returns_a_signal_per_day(self):
        runs = [
            (create_strategy.basic_ml_trading, "Logistic Regression"),
            (create_strategy.basic_ml_trading, "Support Vector Machine"),
            (create_strategy.basic_ml_trading, "Random Forest"),
            (create_strategy.advanced_ml_trading, "XGBoost"),
            (create_strategy.advanced_ml_trading, "LightGBM"),
            (create_strategy.advanced_ml_trading, "Gradient Boosting Classifier"),
            (create_strategy.dl_trading, 1),
        ]
        for run, model in runs:
            with self.subTest(model=model):
                data = self.data.copy()
                if model == "XGBoost":  # XGBoost accepts only labels that start at 0
                    data["Label"] -= 1
                signals, (truth, predictions) = run(model, data)
                self.assertEqual(len(signals), len(data))
                self.assertEqual(len(truth), len(predictions))
                self.assertTrue((signals["Signals"].iloc[:160] == 0).all())

    def test_backtest_settings_table_lists_every_setting(self):
        table = create_backtest.plot_init(
            "SPY", "SPY", 0.03, "2024-01-01", "2024-06-01", 1000, 1, 0.05, 0,
            1, False, 1, False, 10, False, 10, 1,
        )
        self.assertEqual(list(table.columns), ["Configurations", "Values"])
        self.assertEqual(len(table), 17)
        self.assertEqual(table["Values"].iloc[0], "SPY")


if __name__ == "__main__":
    unittest.main()
