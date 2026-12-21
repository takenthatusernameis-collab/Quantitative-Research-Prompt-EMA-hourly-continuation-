# EMA Hourly Continuation — HEART/USDT P8_34

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1117 |
| net_profit_factor | 0.4554 |
| net_win_rate | 0.4136 |
| gross_profit_factor | 0.7633 |
| gross_win_rate | 0.4288 |
| sharpe_ratio | -8.6533 |
| sortino_ratio | -4.0334 |
| max_drawdown | 0.9943 |
| cagr | -0.8709 |
| net_avg_win | 17.9927 |
| net_avg_loss | -27.8689 |
| avg_hold_time_bars | 6.7583 |
| exposure | 0.3431 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
