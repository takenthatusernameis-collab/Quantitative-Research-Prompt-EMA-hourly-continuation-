# EMA Hourly Continuation — SCR/USDT P26_200

**Symbol:** SCR/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.6790 |
| net_win_rate | 0.4864 |
| gross_profit_factor | 0.9437 |
| gross_win_rate | 0.4864 |
| sharpe_ratio | -2.4312 |
| sortino_ratio | -0.6854 |
| max_drawdown | 0.3961 |
| cagr | -0.2803 |
| net_avg_win | 71.7064 |
| net_avg_loss | -99.9976 |
| avg_hold_time_bars | 31.2409 |
| exposure | 0.5727 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
