# EMA Hourly Continuation — COQ/USDT P8_12

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1211 |
| net_profit_factor | 0.2381 |
| net_win_rate | 0.2642 |
| gross_profit_factor | 0.5822 |
| gross_win_rate | 0.2758 |
| sharpe_ratio | -23.3056 |
| sortino_ratio | -15.9450 |
| max_drawdown | 1.0000 |
| cagr | -0.9998 |
| net_avg_win | 9.7674 |
| net_avg_loss | -14.7312 |
| avg_hold_time_bars | 1.6920 |
| exposure | 0.1708 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
