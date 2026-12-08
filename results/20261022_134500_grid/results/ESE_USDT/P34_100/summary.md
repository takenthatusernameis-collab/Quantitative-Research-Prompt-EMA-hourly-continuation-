# EMA Hourly Continuation — ESE/USDT P34_100

**Symbol:** ESE/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 608 |
| net_profit_factor | 0.4650 |
| net_win_rate | 0.4309 |
| gross_profit_factor | 0.7005 |
| gross_win_rate | 0.4359 |
| sharpe_ratio | -5.2212 |
| sortino_ratio | -1.8104 |
| max_drawdown | 0.8928 |
| cagr | -0.5822 |
| net_avg_win | 29.4705 |
| net_avg_loss | -47.9884 |
| avg_hold_time_bars | 11.7928 |
| exposure | 0.3259 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
