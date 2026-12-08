# EMA Hourly Continuation — ELA/USDT P8_12

**Symbol:** ELA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1047 |
| net_profit_factor | 0.1832 |
| net_win_rate | 0.2818 |
| gross_profit_factor | 0.5493 |
| gross_win_rate | 0.3457 |
| sharpe_ratio | -21.3230 |
| sortino_ratio | -13.6529 |
| max_drawdown | 1.0000 |
| cagr | -0.9993 |
| net_avg_win | 7.6037 |
| net_avg_loss | -16.2801 |
| avg_hold_time_bars | 2.1337 |
| exposure | 0.1862 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
