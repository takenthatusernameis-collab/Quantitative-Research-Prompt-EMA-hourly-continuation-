# EMA Hourly Continuation — BAN/USDT P34_55

**Symbol:** BAN/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 491 |
| net_profit_factor | 0.3159 |
| net_win_rate | 0.3768 |
| gross_profit_factor | 0.6569 |
| gross_win_rate | 0.4134 |
| sharpe_ratio | -10.2775 |
| sortino_ratio | -4.3583 |
| max_drawdown | 0.9539 |
| cagr | -0.8918 |
| net_avg_win | 23.7754 |
| net_avg_loss | -45.5002 |
| avg_hold_time_bars | 4.9409 |
| exposure | 0.2022 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
