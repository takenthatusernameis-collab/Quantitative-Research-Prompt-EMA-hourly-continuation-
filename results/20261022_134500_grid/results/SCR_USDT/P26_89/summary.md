# EMA Hourly Continuation — SCR/USDT P26_89

**Symbol:** SCR/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.6203 |
| net_win_rate | 0.4874 |
| gross_profit_factor | 0.9899 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -3.9842 |
| sortino_ratio | -1.5246 |
| max_drawdown | 0.6422 |
| cagr | -0.5110 |
| net_avg_win | 52.8787 |
| net_avg_loss | -81.0434 |
| avg_hold_time_bars | 9.3510 |
| exposure | 0.3086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
