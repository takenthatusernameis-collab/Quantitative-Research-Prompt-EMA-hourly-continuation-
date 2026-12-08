# EMA Hourly Continuation — ORAI/USDT P20_34

**Symbol:** ORAI/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 644 |
| net_profit_factor | 0.4494 |
| net_win_rate | 0.4161 |
| gross_profit_factor | 0.8597 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -9.5022 |
| sortino_ratio | -4.5755 |
| max_drawdown | 0.9576 |
| cagr | -0.9005 |
| net_avg_win | 29.1603 |
| net_avg_loss | -46.2521 |
| avg_hold_time_bars | 3.1941 |
| exposure | 0.1714 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
