# EMA Hourly Continuation — STORJ/USDT P21_34

**Symbol:** STORJ/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 655 |
| net_profit_factor | 0.2680 |
| net_win_rate | 0.3557 |
| gross_profit_factor | 0.7361 |
| gross_win_rate | 0.3893 |
| sharpe_ratio | -13.2058 |
| sortino_ratio | -6.5529 |
| max_drawdown | 0.9896 |
| cagr | -0.9643 |
| net_avg_win | 15.5519 |
| net_avg_loss | -32.0364 |
| avg_hold_time_bars | 3.1725 |
| exposure | 0.1732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
