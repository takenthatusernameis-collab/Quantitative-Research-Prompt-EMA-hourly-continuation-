# EMA Hourly Continuation — SD/USDT P8_89

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 471 |
| net_profit_factor | 0.4777 |
| net_win_rate | 0.4183 |
| gross_profit_factor | 0.7270 |
| gross_win_rate | 0.4268 |
| sharpe_ratio | -6.3015 |
| sortino_ratio | -2.5942 |
| max_drawdown | 0.8297 |
| cagr | -0.7089 |
| net_avg_win | 37.9729 |
| net_avg_loss | -57.1570 |
| avg_hold_time_bars | 14.3992 |
| exposure | 0.5606 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
