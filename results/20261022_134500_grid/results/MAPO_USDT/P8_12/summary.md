# EMA Hourly Continuation — MAPO/USDT P8_12

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.0528 |
| net_win_rate | 0.1596 |
| gross_profit_factor | 0.7039 |
| gross_win_rate | 0.2852 |
| sharpe_ratio | -22.2238 |
| sortino_ratio | -12.9304 |
| max_drawdown | 0.9999 |
| cagr | -0.9993 |
| net_avg_win | 5.9322 |
| net_avg_loss | -21.3275 |
| avg_hold_time_bars | 9.7351 |
| exposure | 0.4778 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
