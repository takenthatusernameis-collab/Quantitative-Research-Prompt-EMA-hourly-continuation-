# EMA Hourly Continuation — POND/USDT P50_200

**Symbol:** POND/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.6305 |
| net_win_rate | 0.4404 |
| gross_profit_factor | 0.8854 |
| gross_win_rate | 0.4513 |
| sharpe_ratio | -3.6391 |
| sortino_ratio | -1.1463 |
| max_drawdown | 0.5915 |
| cagr | -0.4203 |
| net_avg_win | 73.5732 |
| net_avg_loss | -91.8515 |
| avg_hold_time_bars | 17.7653 |
| exposure | 0.4101 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
