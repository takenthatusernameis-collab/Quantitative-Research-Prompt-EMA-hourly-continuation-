# EMA Hourly Continuation — SCR/USDT P8_34

**Symbol:** SCR/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 722 |
| net_profit_factor | 0.5034 |
| net_win_rate | 0.4737 |
| gross_profit_factor | 0.9080 |
| gross_win_rate | 0.4889 |
| sharpe_ratio | -7.3204 |
| sortino_ratio | -3.7386 |
| max_drawdown | 0.9258 |
| cagr | -0.8407 |
| net_avg_win | 27.2483 |
| net_avg_loss | -48.7141 |
| avg_hold_time_bars | 5.6413 |
| exposure | 0.3394 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
