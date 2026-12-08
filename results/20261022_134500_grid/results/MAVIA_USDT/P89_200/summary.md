# EMA Hourly Continuation — MAVIA/USDT P89_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.5297 |
| net_win_rate | 0.4393 |
| gross_profit_factor | 0.8153 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -4.0695 |
| sortino_ratio | -1.1947 |
| max_drawdown | 0.5439 |
| cagr | -0.4362 |
| net_avg_win | 58.3341 |
| net_avg_loss | -86.2967 |
| avg_hold_time_bars | 9.9038 |
| exposure | 0.1973 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
