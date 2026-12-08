# EMA Hourly Continuation — SPX/USDT P8_50

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.5926 |
| net_win_rate | 0.4541 |
| gross_profit_factor | 0.8537 |
| gross_win_rate | 0.4586 |
| sharpe_ratio | -6.1843 |
| sortino_ratio | -3.0289 |
| max_drawdown | 0.8641 |
| cagr | -0.7630 |
| net_avg_win | 41.5745 |
| net_avg_loss | -58.3632 |
| avg_hold_time_bars | 7.7729 |
| exposure | 0.4272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
