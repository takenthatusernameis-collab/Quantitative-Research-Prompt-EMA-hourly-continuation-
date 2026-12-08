# EMA Hourly Continuation — MORPHO/USDT P34_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.4200 |
| net_win_rate | 0.4085 |
| gross_profit_factor | 0.7125 |
| gross_win_rate | 0.4244 |
| sharpe_ratio | -6.6686 |
| sortino_ratio | -2.4558 |
| max_drawdown | 0.8185 |
| cagr | -0.7027 |
| net_avg_win | 38.0978 |
| net_avg_loss | -62.6406 |
| avg_hold_time_bars | 7.7931 |
| exposure | 0.2448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
