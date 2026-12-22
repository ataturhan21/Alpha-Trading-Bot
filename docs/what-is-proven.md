# What is proven

Each claim this project makes, with its proof. The tests are in [`test/`](https://github.com/ataturhan21/Alpha-Trading-Bot/tree/main/test), and [GitHub Actions](https://github.com/ataturhan21/Alpha-Trading-Bot/actions/workflows/regression.yml) runs them. "Demo run" is `demo.py`, whose output is on the [demo page](index.md).

| Claim | Proof | State |
| --- | --- | --- |
| A fresh clone starts with 1 command | `./start.sh --check` starts the app, gets `ok` from its health address and exits 0; the `start` job in GitHub Actions repeats it | proven |
| The app builds signals from RSI, moving averages, Bollinger Bands and momentum | Demo run: 5 strategies, 1 signal per day over 1,000 days | proven |
| The app builds signals with machine learning | `test_full_install.py`: `test_every_learning_strategy_returns_a_signal_per_day`, 7 models | proven |
| Strategies can be combined with `and`, `or`, `not` and parentheses | `test_strategy_logic.py`: `test_documented_uppercase_references`, `test_parentheses_and_sell_precedence` | proven |
| Sell wins when buy and sell both match | `test_strategy_logic.py`: `test_parentheses_and_sell_precedence` | proven |
| A strategy expression never runs as Python code | `test_strategy_logic.py`: `test_rejects_python_execution_and_unsupported_syntax` | proven |
| Combining strategies leaves the originals unchanged, and rejects dates that do not line up | `test_strategy_logic.py`: `test_inputs_are_not_modified`, `test_rejects_misaligned_indexes` | proven |
| Price files load from CSV and XLSX, and other types are refused | `test_data_io.py`: `test_reads_csv_by_extension`, `test_reads_xlsx_by_extension`, `test_rejects_unsupported_extensions` | proven |
| Data can be downloaded as an Excel file | `test_data_io.py`: `test_excel_download_contains_the_data` | proven |
| The optimizer prefers settings with higher scores | `test_optimization.py`: `test_higher_scores_get_higher_weights` | proven |
| The tests need no network access | They run on made-up data; only package installation downloads anything | proven |

## Not proven yet

| Claim | What is missing | State |
| --- | --- | --- |
| Any strategy makes money | No test on a separate period of real prices. Past or random prices do not show future results | not proven |
| The optimizer finds the best settings | Only its selection weights are tested, not a full search | not proven |
| Live price data always loads | It depends on Yahoo Finance, FRED and BLS, which can change or refuse requests. No automatic test covers them | not proven |
| A full backtest in the app gives right profit and loss | It ran by hand on 501 days of real prices without an error, but its numbers are not checked against a 2nd tool | not proven |
| Candlestick, support and resistance, and correlation strategies | They have no test yet | not proven |
| The earlier hosted web app works | Its address redirects through a sign-in service, so its state could not be checked. The README no longer links it | not proven |
