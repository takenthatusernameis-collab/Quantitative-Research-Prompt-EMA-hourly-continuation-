# EMA Hourly Continuation — GHX/USDT P34_100

**Symbol:** GHX/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.2753 |
| net_win_rate | 0.3566 |
| gross_profit_factor | 0.5080 |
| gross_win_rate | 0.3691 |
| sharpe_ratio | -8.9723 |
| sortino_ratio | -3.4363 |
| max_drawdown | 0.9057 |
| cagr | -0.8193 |
| net_avg_win | 24.0094 |
| net_avg_loss | -48.3467 |
| avg_hold_time_bars | 8.3017 |
| exposure | 0.2774 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
