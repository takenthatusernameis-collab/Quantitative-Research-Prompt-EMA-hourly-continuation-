# EMA Hourly Continuation — GODS/USDT P89_144

**Symbol:** GODS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 213 |
| net_profit_factor | 0.4748 |
| net_win_rate | 0.4601 |
| gross_profit_factor | 0.9835 |
| gross_win_rate | 0.4977 |
| sharpe_ratio | -4.4148 |
| sortino_ratio | -1.2412 |
| max_drawdown | 0.5752 |
| cagr | -0.4501 |
| net_avg_win | 51.5823 |
| net_avg_loss | -92.5832 |
| avg_hold_time_bars | 7.4789 |
| exposure | 0.1328 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
