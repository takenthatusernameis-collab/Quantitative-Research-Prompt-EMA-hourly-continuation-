# EMA Hourly Continuation — PEAQ/USDT P34_55

**Symbol:** PEAQ/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.4054 |
| net_win_rate | 0.4328 |
| gross_profit_factor | 0.7326 |
| gross_win_rate | 0.4487 |
| sharpe_ratio | -6.8869 |
| sortino_ratio | -2.7526 |
| max_drawdown | 0.8517 |
| cagr | -0.7373 |
| net_avg_win | 30.1327 |
| net_avg_loss | -56.7184 |
| avg_hold_time_bars | 3.9317 |
| exposure | 0.1438 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
