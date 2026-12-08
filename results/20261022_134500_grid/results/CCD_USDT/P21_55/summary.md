# EMA Hourly Continuation — CCD/USDT P21_55

**Symbol:** CCD/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 772 |
| net_profit_factor | 0.2556 |
| net_win_rate | 0.4132 |
| gross_profit_factor | 0.8049 |
| gross_win_rate | 0.4456 |
| sharpe_ratio | -8.1289 |
| sortino_ratio | -3.1390 |
| max_drawdown | 0.9850 |
| cagr | -0.8104 |
| net_avg_win | 10.6019 |
| net_avg_loss | -29.2082 |
| avg_hold_time_bars | 6.7034 |
| exposure | 0.2342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
