# EMA Hourly Continuation — DMTR/USDT P21_200

**Symbol:** DMTR/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.6683 |
| net_win_rate | 0.4805 |
| gross_profit_factor | 0.9017 |
| gross_win_rate | 0.4805 |
| sharpe_ratio | -2.4334 |
| sortino_ratio | -0.7066 |
| max_drawdown | 0.4012 |
| cagr | -0.2834 |
| net_avg_win | 66.5134 |
| net_avg_loss | -92.0653 |
| avg_hold_time_bars | 27.2987 |
| exposure | 0.5255 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
