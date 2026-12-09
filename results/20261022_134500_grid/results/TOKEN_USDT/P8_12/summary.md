# EMA Hourly Continuation — TOKEN/USDT P8_12

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 979 |
| net_profit_factor | 0.2447 |
| net_win_rate | 0.3555 |
| gross_profit_factor | 0.7795 |
| gross_win_rate | 0.4086 |
| sharpe_ratio | -17.9467 |
| sortino_ratio | -10.9697 |
| max_drawdown | 0.9997 |
| cagr | -0.9974 |
| net_avg_win | 9.3071 |
| net_avg_loss | -20.9762 |
| avg_hold_time_bars | 1.9949 |
| exposure | 0.1628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
