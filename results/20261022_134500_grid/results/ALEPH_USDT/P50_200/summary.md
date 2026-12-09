# EMA Hourly Continuation — ALEPH/USDT P50_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.4929 |
| net_win_rate | 0.4337 |
| gross_profit_factor | 0.7389 |
| gross_win_rate | 0.4378 |
| sharpe_ratio | -4.3687 |
| sortino_ratio | -1.3033 |
| max_drawdown | 0.5837 |
| cagr | -0.4691 |
| net_avg_win | 52.1893 |
| net_avg_loss | -81.1019 |
| avg_hold_time_bars | 15.9478 |
| exposure | 0.3309 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
