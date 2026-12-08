# EMA Hourly Continuation — GODS/USDT P8_144

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6155 |
| net_win_rate | 0.4733 |
| gross_profit_factor | 0.9219 |
| gross_win_rate | 0.4847 |
| sharpe_ratio | -3.1086 |
| sortino_ratio | -0.9424 |
| max_drawdown | 0.4905 |
| cagr | -0.3726 |
| net_avg_win | 60.9338 |
| net_avg_loss | -88.9483 |
| avg_hold_time_bars | 31.7023 |
| exposure | 0.6922 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
