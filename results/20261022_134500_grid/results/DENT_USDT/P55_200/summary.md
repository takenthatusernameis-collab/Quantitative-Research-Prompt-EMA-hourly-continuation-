# EMA Hourly Continuation — DENT/USDT P55_200

**Symbol:** DENT/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 286 |
| net_profit_factor | 0.4940 |
| net_win_rate | 0.3951 |
| gross_profit_factor | 0.6888 |
| gross_win_rate | 0.3986 |
| sharpe_ratio | -5.3209 |
| sortino_ratio | -1.7021 |
| max_drawdown | 0.6890 |
| cagr | -0.5566 |
| net_avg_win | 58.0305 |
| net_avg_loss | -76.7327 |
| avg_hold_time_bars | 20.0315 |
| exposure | 0.4774 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
