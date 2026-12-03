# EMA Hourly Continuation — SUKU/USDT P12_26

**Symbol:** SUKU/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1056 |
| net_profit_factor | 0.4396 |
| net_win_rate | 0.4205 |
| gross_profit_factor | 0.9586 |
| gross_win_rate | 0.4460 |
| sharpe_ratio | -9.4867 |
| sortino_ratio | -4.3746 |
| max_drawdown | 0.9957 |
| cagr | -0.8860 |
| net_avg_win | 17.5913 |
| net_avg_loss | -29.0322 |
| avg_hold_time_bars | 4.7008 |
| exposure | 0.2256 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
