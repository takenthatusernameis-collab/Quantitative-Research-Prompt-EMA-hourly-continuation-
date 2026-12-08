# EMA Hourly Continuation — WOD/USDT P26_89

**Symbol:** WOD/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.4841 |
| net_win_rate | 0.4596 |
| gross_profit_factor | 0.9183 |
| gross_win_rate | 0.4773 |
| sharpe_ratio | -5.2476 |
| sortino_ratio | -1.9555 |
| max_drawdown | 0.7474 |
| cagr | -0.6293 |
| net_avg_win | 38.3111 |
| net_avg_loss | -67.3072 |
| avg_hold_time_bars | 10.0631 |
| exposure | 0.3321 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
