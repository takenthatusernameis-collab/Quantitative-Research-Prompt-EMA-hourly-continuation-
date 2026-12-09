# EMA Hourly Continuation — POLS/USDT P34_50

**Symbol:** POLS/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 616 |
| net_profit_factor | 0.2796 |
| net_win_rate | 0.3052 |
| gross_profit_factor | 0.6821 |
| gross_win_rate | 0.3344 |
| sharpe_ratio | -14.1321 |
| sortino_ratio | -6.8031 |
| max_drawdown | 0.9913 |
| cagr | -0.9684 |
| net_avg_win | 20.4588 |
| net_avg_loss | -32.1455 |
| avg_hold_time_bars | 3.6558 |
| exposure | 0.1877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
