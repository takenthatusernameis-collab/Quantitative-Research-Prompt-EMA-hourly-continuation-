# EMA Hourly Continuation — HEART/USDT P12_144

**Symbol:** HEART/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.6347 |
| net_win_rate | 0.4844 |
| gross_profit_factor | 0.8977 |
| gross_win_rate | 0.4888 |
| sharpe_ratio | -2.5352 |
| sortino_ratio | -0.7425 |
| max_drawdown | 0.6471 |
| cagr | -0.3080 |
| net_avg_win | 48.2942 |
| net_avg_loss | -71.4836 |
| avg_hold_time_bars | 31.2210 |
| exposure | 0.6358 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
