# EMA Hourly Continuation — ELA/USDT P50_100

**Symbol:** ELA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 410 |
| net_profit_factor | 0.3502 |
| net_win_rate | 0.3829 |
| gross_profit_factor | 0.6708 |
| gross_win_rate | 0.3951 |
| sharpe_ratio | -8.0267 |
| sortino_ratio | -3.1157 |
| max_drawdown | 0.8774 |
| cagr | -0.7810 |
| net_avg_win | 30.0432 |
| net_avg_loss | -53.2330 |
| avg_hold_time_bars | 6.0537 |
| exposure | 0.2068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
