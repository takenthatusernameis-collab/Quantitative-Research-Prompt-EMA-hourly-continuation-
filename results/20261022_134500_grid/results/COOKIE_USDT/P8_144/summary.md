# EMA Hourly Continuation — COOKIE/USDT P8_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.5259 |
| net_win_rate | 0.4183 |
| gross_profit_factor | 0.7593 |
| gross_win_rate | 0.4335 |
| sharpe_ratio | -4.3576 |
| sortino_ratio | -1.3438 |
| max_drawdown | 0.5854 |
| cagr | -0.4718 |
| net_avg_win | 58.7761 |
| net_avg_loss | -80.3502 |
| avg_hold_time_bars | 34.9772 |
| exposure | 0.7666 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
