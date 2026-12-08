# EMA Hourly Continuation — BAN/USDT P21_55

**Symbol:** BAN/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 498 |
| net_profit_factor | 0.4062 |
| net_win_rate | 0.3976 |
| gross_profit_factor | 0.7638 |
| gross_win_rate | 0.4277 |
| sharpe_ratio | -8.7951 |
| sortino_ratio | -3.7392 |
| max_drawdown | 0.9263 |
| cagr | -0.8428 |
| net_avg_win | 31.8038 |
| net_avg_loss | -51.6798 |
| avg_hold_time_bars | 7.3855 |
| exposure | 0.3065 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
