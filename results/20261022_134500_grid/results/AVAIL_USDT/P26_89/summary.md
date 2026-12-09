# EMA Hourly Continuation — AVAIL/USDT P26_89

**Symbol:** AVAIL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.3557 |
| net_win_rate | 0.3774 |
| gross_profit_factor | 0.6145 |
| gross_win_rate | 0.3939 |
| sharpe_ratio | -8.7391 |
| sortino_ratio | -3.4131 |
| max_drawdown | 0.9109 |
| cagr | -0.8237 |
| net_avg_win | 31.3077 |
| net_avg_loss | -53.3370 |
| avg_hold_time_bars | 9.4033 |
| exposure | 0.3322 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
