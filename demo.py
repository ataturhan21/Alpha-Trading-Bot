"""Run the app's own trading strategies on made-up prices, offline, and print what each one did.

The prices are a seeded random walk, so every run prints the same numbers. They say nothing about real markets.
"""

import logging
import sys
from pathlib import Path

import numpy as np
import pandas as pd

logging.disable(logging.WARNING)
sys.path.insert(0, str(Path(__file__).resolve().parent / "app"))

import create_strategy as strategies  # noqa: E402
import lightgbm  # noqa: E402

lightgbm.register_logger(logging.getLogger("lightgbm"))

DAYS = 1000


def made_up_prices():
    random = np.random.default_rng(42)
    close = 100 * np.exp(np.cumsum(random.normal(0, 0.015, DAYS)))
    open_ = np.concatenate([[100.0], close[:-1]])
    spread = np.abs(random.normal(0, 0.005, (2, DAYS)))
    return pd.DataFrame(
        {
            "Open": open_,
            "High": np.maximum(open_, close) * (1 + spread[0]),
            "Low": np.minimum(open_, close) * (1 - spread[1]),
            "Close": close,
            "Volume": random.integers(1_000, 10_000, DAYS),
        },
        index=pd.bdate_range("2020-01-01", periods=DAYS, name="Date"),
    )


def main():
    np.random.seed(42)  # the neural network starts from random weights
    prices = made_up_prices()
    runs = {
        "RSI": strategies.rsi_trading,
        "SMA 50/200": strategies.sma_trading,
        "EMA 50/200": strategies.ema_trading,
        "Bollinger Bands": strategies.bb_trading,
        "3-day momentum": strategies.momentum_day_trading,
    }
    print(f"{DAYS} made-up trading days, seed 42")
    print(f"{'Strategy':<24}{'Buy':>6}{'Sell':>6}{'Hold':>6}")
    results = {}
    for name, run in runs.items():
        results[name] = run(prices.copy())
    results["RSI and Bollinger"] = strategies.mix_strategies(
        [results["RSI"], results["Bollinger Bands"]], "s1 and s2"
    )
    lessons = prices.assign(
        Label=(prices["Close"].shift(-1) > prices["Close"]).map({True: 1, False: 2})
    )
    for name, train in {
        "Logistic Regression": strategies.basic_ml_trading,
        "LightGBM": strategies.advanced_ml_trading,
    }.items():
        results[name], _ = train(name, lessons.copy())
    results["Neural network, 1 layer"], _ = strategies.dl_trading(1, lessons.copy())
    for name, frame in results.items():
        counts = frame["Signals"].value_counts()
        buy, sell, hold = (int(counts.get(key, 0)) for key in (1, 2, 0))
        print(f"{name:<24}{buy:>6}{sell:>6}{hold:>6}")
        if buy + sell == 0 or buy + sell + hold != DAYS:
            sys.exit(f"FAILED: {name} gave no usable signals")
    print(f"OK: {len(results)} strategies ran")


if __name__ == "__main__":
    main()
