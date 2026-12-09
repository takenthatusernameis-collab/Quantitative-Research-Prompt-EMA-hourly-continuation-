# EMA Hourly Continuation — DAO/USDT P26_144

**Symbol:** DAO/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 420 |
| net_profit_factor | 0.2521 |
| net_win_rate | 0.3214 |
| gross_profit_factor | 0.4155 |
| gross_win_rate | 0.3262 |
| sharpe_ratio | -9.7298 |
| sortino_ratio | -3.8390 |
| max_drawdown | 0.9246 |
| cagr | -0.8453 |
| net_avg_win | 23.0314 |
| net_avg_loss | -43.2753 |
| avg_hold_time_bars | 13.2262 |
| exposure | 0.4629 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
