# Alpha TradingBot: recorded run

This is the real output of [`demo.py`](https://github.com/ataturhan21/Alpha-Trading-Bot/blob/main/demo.py), run on the current code. It feeds 1,000 made-up trading days to 9 of the app's own strategies and counts the days each one says buy, sell or hold.

**What it shows:** the strategies run on the locked packages and return 1 signal for every day.

**What it does not show:** profit. The prices are random, so good or bad results on them mean nothing. This is not financial advice.

## Output

```text
1000 made-up trading days, seed 42
Strategy                   Buy  Sell  Hold
RSI                         56    28   916
SMA 50/200                   3     3   994
EMA 50/200                   6     6   988
Bollinger Bands             68    59   873
3-day momentum             145   137   718
RSI and Bollinger           24    11   965
Logistic Regression        165    35   800
LightGBM                   142    58   800
Neural network, 1 layer      0   200   800
OK: 9 strategies ran
```

The 3 machine-learning strategies learn from the first 800 days, so they hold on those days and only decide on the last 200. Their counts can differ a little from computer to computer. Scikit-learn also prints a warning that logistic regression stopped before it settled; it is left out here.

## Open the full app

```bash
git clone https://github.com/ataturhan21/Alpha-Trading-Bot.git
cd Alpha-Trading-Bot
./start.sh
```

It needs [uv](https://docs.astral.sh/uv/getting-started/installation/). The app opens at http://localhost:8501 with pages for data, strategies, backtests, optimization and feedback.

[What is proven, and what is not](what-is-proven.md) · [Source code](https://github.com/ataturhan21/Alpha-Trading-Bot)
