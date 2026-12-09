# EMA Hourly Continuation — DENT/USDT P34_200

**Symbol:** DENT/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 150 |
| net_profit_factor | 0.6153 |
| net_win_rate | 0.4267 |
| gross_profit_factor | 0.7702 |
| gross_win_rate | 0.4267 |
| sharpe_ratio | -2.5559 |
| sortino_ratio | -0.5917 |
| max_drawdown | 0.3235 |
| cagr | -0.2434 |
| net_avg_win | 79.3432 |
| net_avg_loss | -95.9627 |
| avg_hold_time_bars | 55.7067 |
| exposure | 0.6963 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
