# EMA Hourly Continuation — FORT/USDT P55_144

**Symbol:** FORT/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.4732 |
| net_win_rate | 0.4159 |
| gross_profit_factor | 0.7303 |
| gross_win_rate | 0.4222 |
| sharpe_ratio | -5.3645 |
| sortino_ratio | -1.8170 |
| max_drawdown | 0.7128 |
| cagr | -0.5751 |
| net_avg_win | 47.5386 |
| net_avg_loss | -71.5221 |
| avg_hold_time_bars | 9.6159 |
| exposure | 0.2504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
