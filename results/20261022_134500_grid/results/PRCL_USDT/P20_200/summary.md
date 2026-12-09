# EMA Hourly Continuation — PRCL/USDT P20_200

**Symbol:** PRCL/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.6044 |
| net_win_rate | 0.4312 |
| gross_profit_factor | 0.8087 |
| gross_win_rate | 0.4364 |
| sharpe_ratio | -4.7660 |
| sortino_ratio | -1.7726 |
| max_drawdown | 0.7173 |
| cagr | -0.5686 |
| net_avg_win | 63.2233 |
| net_avg_loss | -79.2859 |
| avg_hold_time_bars | 15.8468 |
| exposure | 0.5043 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
