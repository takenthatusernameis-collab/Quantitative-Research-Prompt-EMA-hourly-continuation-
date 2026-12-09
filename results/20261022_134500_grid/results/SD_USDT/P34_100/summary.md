# EMA Hourly Continuation — SD/USDT P34_100

**Symbol:** SD/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.4343 |
| net_win_rate | 0.3984 |
| gross_profit_factor | 0.7044 |
| gross_win_rate | 0.4119 |
| sharpe_ratio | -6.5130 |
| sortino_ratio | -2.3703 |
| max_drawdown | 0.8023 |
| cagr | -0.6805 |
| net_avg_win | 41.4242 |
| net_avg_loss | -63.1532 |
| avg_hold_time_bars | 9.0190 |
| exposure | 0.2751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
