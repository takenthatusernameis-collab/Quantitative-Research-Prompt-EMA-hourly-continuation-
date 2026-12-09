# EMA Hourly Continuation — WILD/USDT P34_89

**Symbol:** WILD/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.6249 |
| net_win_rate | 0.4459 |
| gross_profit_factor | 0.9020 |
| gross_win_rate | 0.4536 |
| sharpe_ratio | -4.4298 |
| sortino_ratio | -1.6678 |
| max_drawdown | 0.6671 |
| cagr | -0.5426 |
| net_avg_win | 63.2998 |
| net_avg_loss | -81.5130 |
| avg_hold_time_bars | 7.5928 |
| exposure | 0.2455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
