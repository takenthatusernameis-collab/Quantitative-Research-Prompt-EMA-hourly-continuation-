# EMA Hourly Continuation — MAVIA/USDT P50_89

**Symbol:** MAVIA/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.4471 |
| net_win_rate | 0.4250 |
| gross_profit_factor | 0.8339 |
| gross_win_rate | 0.4425 |
| sharpe_ratio | -7.1826 |
| sortino_ratio | -2.7326 |
| max_drawdown | 0.8492 |
| cagr | -0.7488 |
| net_avg_win | 40.3894 |
| net_avg_loss | -66.7765 |
| avg_hold_time_bars | 4.9675 |
| exposure | 0.1656 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
