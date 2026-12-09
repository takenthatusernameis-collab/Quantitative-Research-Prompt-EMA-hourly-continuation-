# EMA Hourly Continuation — TOKEN/USDT P20_89

**Symbol:** TOKEN/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.5663 |
| net_win_rate | 0.4751 |
| gross_profit_factor | 0.8970 |
| gross_win_rate | 0.4751 |
| sharpe_ratio | -4.8099 |
| sortino_ratio | -1.7773 |
| max_drawdown | 0.7015 |
| cagr | -0.5834 |
| net_avg_win | 50.4059 |
| net_avg_loss | -80.5487 |
| avg_hold_time_bars | 13.3228 |
| exposure | 0.4230 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
