# EMA Hourly Continuation — TLOS/USDT P34_50

**Symbol:** TLOS/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.2740 |
| net_win_rate | 0.3912 |
| gross_profit_factor | 0.8690 |
| gross_win_rate | 0.4385 |
| sharpe_ratio | -9.5117 |
| sortino_ratio | -3.3536 |
| max_drawdown | 0.9161 |
| cagr | -0.8346 |
| net_avg_win | 27.8450 |
| net_avg_loss | -65.2961 |
| avg_hold_time_bars | 3.9968 |
| exposure | 0.1056 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
