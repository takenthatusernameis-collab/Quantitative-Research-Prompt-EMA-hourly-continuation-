# EMA Hourly Continuation — BRISE/USDT P8_34

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 940 |
| net_profit_factor | 0.2975 |
| net_win_rate | 0.3096 |
| gross_profit_factor | 0.4955 |
| gross_win_rate | 0.3096 |
| sharpe_ratio | -15.5906 |
| sortino_ratio | -9.2508 |
| max_drawdown | 0.9976 |
| cagr | -0.9873 |
| net_avg_win | 14.5153 |
| net_avg_loss | -21.8780 |
| avg_hold_time_bars | 4.0596 |
| exposure | 0.3180 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
