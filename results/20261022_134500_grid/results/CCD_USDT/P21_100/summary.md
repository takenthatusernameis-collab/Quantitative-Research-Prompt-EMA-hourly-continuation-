# EMA Hourly Continuation — CCD/USDT P21_100

**Symbol:** CCD/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 584 |
| net_profit_factor | 0.4912 |
| net_win_rate | 0.4503 |
| gross_profit_factor | 0.8853 |
| gross_win_rate | 0.4658 |
| sharpe_ratio | -4.5559 |
| sortino_ratio | -1.5214 |
| max_drawdown | 0.8602 |
| cagr | -0.5310 |
| net_avg_win | 31.2681 |
| net_avg_loss | -52.1587 |
| avg_hold_time_bars | 14.4795 |
| exposure | 0.3826 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
