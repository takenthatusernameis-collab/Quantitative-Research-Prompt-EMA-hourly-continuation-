# EMA Hourly Continuation — SWELL/USDT P34_100

**Symbol:** SWELL/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 407 |
| net_profit_factor | 0.5380 |
| net_win_rate | 0.4251 |
| gross_profit_factor | 0.8214 |
| gross_win_rate | 0.4324 |
| sharpe_ratio | -5.9957 |
| sortino_ratio | -2.3055 |
| max_drawdown | 0.7969 |
| cagr | -0.6700 |
| net_avg_win | 52.5649 |
| net_avg_loss | -72.2356 |
| avg_hold_time_bars | 8.2039 |
| exposure | 0.2782 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
