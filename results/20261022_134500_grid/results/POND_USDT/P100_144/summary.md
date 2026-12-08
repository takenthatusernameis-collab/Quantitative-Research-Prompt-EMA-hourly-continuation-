# EMA Hourly Continuation — POND/USDT P100_144

**Symbol:** POND/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.4737 |
| net_win_rate | 0.4361 |
| gross_profit_factor | 0.9406 |
| gross_win_rate | 0.4579 |
| sharpe_ratio | -5.7044 |
| sortino_ratio | -1.9660 |
| max_drawdown | 0.7341 |
| cagr | -0.6065 |
| net_avg_win | 46.3724 |
| net_avg_loss | -75.7149 |
| avg_hold_time_bars | 4.6293 |
| exposure | 0.1238 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
