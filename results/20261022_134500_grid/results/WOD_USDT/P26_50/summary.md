# EMA Hourly Continuation — WOD/USDT P26_50

**Symbol:** WOD/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 496 |
| net_profit_factor | 0.3405 |
| net_win_rate | 0.4173 |
| gross_profit_factor | 0.8674 |
| gross_win_rate | 0.4516 |
| sharpe_ratio | -8.3987 |
| sortino_ratio | -3.5181 |
| max_drawdown | 0.9182 |
| cagr | -0.8383 |
| net_avg_win | 22.8888 |
| net_avg_loss | -48.1446 |
| avg_hold_time_bars | 4.6210 |
| exposure | 0.1910 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
