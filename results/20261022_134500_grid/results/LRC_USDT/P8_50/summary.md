# EMA Hourly Continuation — LRC/USDT P8_50

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 751 |
| net_profit_factor | 0.4186 |
| net_win_rate | 0.3768 |
| gross_profit_factor | 0.7046 |
| gross_win_rate | 0.3875 |
| sharpe_ratio | -11.2413 |
| sortino_ratio | -5.8782 |
| max_drawdown | 0.9810 |
| cagr | -0.9435 |
| net_avg_win | 24.9467 |
| net_avg_loss | -36.0352 |
| avg_hold_time_bars | 7.2024 |
| exposure | 0.4507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
