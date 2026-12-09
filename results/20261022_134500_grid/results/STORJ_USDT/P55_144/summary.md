# EMA Hourly Continuation — STORJ/USDT P55_144

**Symbol:** STORJ/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.4904 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.8431 |
| gross_win_rate | 0.4549 |
| sharpe_ratio | -4.8046 |
| sortino_ratio | -1.5482 |
| max_drawdown | 0.6540 |
| cagr | -0.5274 |
| net_avg_win | 48.2470 |
| net_avg_loss | -78.7093 |
| avg_hold_time_bars | 14.1076 |
| exposure | 0.3386 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
