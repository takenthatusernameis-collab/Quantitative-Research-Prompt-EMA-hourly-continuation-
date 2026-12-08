# EMA Hourly Continuation — PEAQ/USDT P12_144

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.8510 |
| net_win_rate | 0.5312 |
| gross_profit_factor | 1.1165 |
| gross_win_rate | 0.5312 |
| sharpe_ratio | -1.0785 |
| sortino_ratio | -0.3536 |
| max_drawdown | 0.3506 |
| cagr | -0.1552 |
| net_avg_win | 76.9681 |
| net_avg_loss | -102.5060 |
| avg_hold_time_bars | 27.0243 |
| exposure | 0.6486 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
