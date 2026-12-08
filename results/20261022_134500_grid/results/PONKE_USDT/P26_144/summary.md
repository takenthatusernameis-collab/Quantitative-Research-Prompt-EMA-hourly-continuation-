# EMA Hourly Continuation — PONKE/USDT P26_144

**Symbol:** PONKE/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.6328 |
| net_win_rate | 0.4525 |
| gross_profit_factor | 0.9101 |
| gross_win_rate | 0.4553 |
| sharpe_ratio | -4.3207 |
| sortino_ratio | -1.5461 |
| max_drawdown | 0.6737 |
| cagr | -0.5218 |
| net_avg_win | 67.9749 |
| net_avg_loss | -88.7820 |
| avg_hold_time_bars | 16.2095 |
| exposure | 0.4797 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
