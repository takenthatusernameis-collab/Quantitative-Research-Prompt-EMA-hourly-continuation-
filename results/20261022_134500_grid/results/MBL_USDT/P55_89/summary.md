# EMA Hourly Continuation — MBL/USDT P55_89

**Symbol:** MBL/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.1983 |
| net_win_rate | 0.3204 |
| gross_profit_factor | 0.5316 |
| gross_win_rate | 0.3398 |
| sharpe_ratio | -11.5393 |
| sortino_ratio | -4.5461 |
| max_drawdown | 0.9610 |
| cagr | -0.9034 |
| net_avg_win | 17.9943 |
| net_avg_loss | -42.7818 |
| avg_hold_time_bars | 7.2840 |
| exposure | 0.2480 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
