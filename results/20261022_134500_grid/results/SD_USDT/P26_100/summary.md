# EMA Hourly Continuation — SD/USDT P26_100

**Symbol:** SD/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.4276 |
| net_win_rate | 0.3895 |
| gross_profit_factor | 0.6450 |
| gross_win_rate | 0.3978 |
| sharpe_ratio | -6.4946 |
| sortino_ratio | -2.3332 |
| max_drawdown | 0.7974 |
| cagr | -0.6774 |
| net_avg_win | 41.8732 |
| net_avg_loss | -62.4787 |
| avg_hold_time_bars | 11.8812 |
| exposure | 0.3555 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
