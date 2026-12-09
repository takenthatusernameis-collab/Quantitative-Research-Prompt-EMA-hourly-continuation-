# EMA Hourly Continuation — PRCL/USDT P55_89

**Symbol:** PRCL/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 461 |
| net_profit_factor | 0.4374 |
| net_win_rate | 0.4100 |
| gross_profit_factor | 0.7994 |
| gross_win_rate | 0.4295 |
| sharpe_ratio | -8.2541 |
| sortino_ratio | -3.3656 |
| max_drawdown | 0.9078 |
| cagr | -0.8144 |
| net_avg_win | 37.1136 |
| net_avg_loss | -58.9611 |
| avg_hold_time_bars | 3.6703 |
| exposure | 0.1398 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
