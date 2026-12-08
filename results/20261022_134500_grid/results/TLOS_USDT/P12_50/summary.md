# EMA Hourly Continuation — TLOS/USDT P12_50

**Symbol:** TLOS/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.4375 |
| net_win_rate | 0.4354 |
| gross_profit_factor | 1.0049 |
| gross_win_rate | 0.4809 |
| sharpe_ratio | -7.5987 |
| sortino_ratio | -2.9391 |
| max_drawdown | 0.8789 |
| cagr | -0.7815 |
| net_avg_win | 37.4154 |
| net_avg_loss | -65.9501 |
| avg_hold_time_bars | 10.3014 |
| exposure | 0.3588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
