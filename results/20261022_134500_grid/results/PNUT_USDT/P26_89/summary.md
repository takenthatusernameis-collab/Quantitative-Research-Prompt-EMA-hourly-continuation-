# EMA Hourly Continuation — PNUT/USDT P26_89

**Symbol:** PNUT/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.4812 |
| net_win_rate | 0.4062 |
| gross_profit_factor | 0.7882 |
| gross_win_rate | 0.4255 |
| sharpe_ratio | -6.8161 |
| sortino_ratio | -2.6164 |
| max_drawdown | 0.8339 |
| cagr | -0.7275 |
| net_avg_win | 45.7609 |
| net_avg_loss | -65.0724 |
| avg_hold_time_bars | 9.7957 |
| exposure | 0.3368 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
