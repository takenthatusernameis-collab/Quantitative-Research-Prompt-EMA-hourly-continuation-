# EMA Hourly Continuation — PEAQ/USDT P26_144

**Symbol:** PEAQ/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 283 |
| net_profit_factor | 0.7327 |
| net_win_rate | 0.4982 |
| gross_profit_factor | 1.0066 |
| gross_win_rate | 0.5053 |
| sharpe_ratio | -2.1538 |
| sortino_ratio | -0.6960 |
| max_drawdown | 0.3928 |
| cagr | -0.2788 |
| net_avg_win | 70.1585 |
| net_avg_loss | -95.0807 |
| avg_hold_time_bars | 17.6148 |
| exposure | 0.4154 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
