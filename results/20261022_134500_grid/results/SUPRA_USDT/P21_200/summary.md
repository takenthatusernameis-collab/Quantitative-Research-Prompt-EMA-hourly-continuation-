# EMA Hourly Continuation — SUPRA/USDT P21_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.6464 |
| net_win_rate | 0.4551 |
| gross_profit_factor | 0.8429 |
| gross_win_rate | 0.4583 |
| sharpe_ratio | -3.3113 |
| sortino_ratio | -1.1061 |
| max_drawdown | 0.5303 |
| cagr | -0.4133 |
| net_avg_win | 66.7064 |
| net_avg_loss | -86.2047 |
| avg_hold_time_bars | 22.1026 |
| exposure | 0.5747 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
