# EMA Hourly Continuation — GIGA/USDT P26_89

**Symbol:** GIGA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.5420 |
| net_win_rate | 0.4142 |
| gross_profit_factor | 0.7701 |
| gross_win_rate | 0.4191 |
| sharpe_ratio | -5.8941 |
| sortino_ratio | -2.2623 |
| max_drawdown | 0.7803 |
| cagr | -0.6597 |
| net_avg_win | 54.2261 |
| net_avg_loss | -70.7411 |
| avg_hold_time_bars | 9.8480 |
| exposure | 0.3321 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
