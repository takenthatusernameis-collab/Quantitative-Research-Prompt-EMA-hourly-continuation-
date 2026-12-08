# EMA Hourly Continuation — ORAI/USDT P12_100

**Symbol:** ORAI/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 444 |
| net_profit_factor | 0.7458 |
| net_win_rate | 0.4865 |
| gross_profit_factor | 0.9730 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -2.8015 |
| sortino_ratio | -1.1344 |
| max_drawdown | 0.5297 |
| cagr | -0.4119 |
| net_avg_win | 70.1879 |
| net_avg_loss | -89.1557 |
| avg_hold_time_bars | 13.7297 |
| exposure | 0.5080 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
