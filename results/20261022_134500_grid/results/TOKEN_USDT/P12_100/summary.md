# EMA Hourly Continuation — TOKEN/USDT P12_100

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.5970 |
| net_win_rate | 0.4734 |
| gross_profit_factor | 0.9468 |
| gross_win_rate | 0.4894 |
| sharpe_ratio | -4.0781 |
| sortino_ratio | -1.4989 |
| max_drawdown | 0.6280 |
| cagr | -0.5142 |
| net_avg_win | 52.2638 |
| net_avg_loss | -78.7018 |
| avg_hold_time_bars | 18.3351 |
| exposure | 0.5745 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
