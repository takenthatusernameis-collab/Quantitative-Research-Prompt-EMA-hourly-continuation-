# EMA Hourly Continuation — ESE/USDT P21_100

**Symbol:** ESE/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 586 |
| net_profit_factor | 0.5812 |
| net_win_rate | 0.4710 |
| gross_profit_factor | 0.8381 |
| gross_win_rate | 0.4727 |
| sharpe_ratio | -3.7505 |
| sortino_ratio | -1.2761 |
| max_drawdown | 0.8022 |
| cagr | -0.4579 |
| net_avg_win | 39.4862 |
| net_avg_loss | -60.4835 |
| avg_hold_time_bars | 17.9454 |
| exposure | 0.4780 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
