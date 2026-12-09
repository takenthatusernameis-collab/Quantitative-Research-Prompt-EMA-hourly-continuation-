# EMA Hourly Continuation — DENT/USDT P89_144

**Symbol:** DENT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.3997 |
| net_win_rate | 0.3561 |
| gross_profit_factor | 0.6363 |
| gross_win_rate | 0.3611 |
| sharpe_ratio | -8.3716 |
| sortino_ratio | -3.1931 |
| max_drawdown | 0.8854 |
| cagr | -0.7894 |
| net_avg_win | 41.6367 |
| net_avg_loss | -57.5944 |
| avg_hold_time_bars | 7.2298 |
| exposure | 0.2386 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
