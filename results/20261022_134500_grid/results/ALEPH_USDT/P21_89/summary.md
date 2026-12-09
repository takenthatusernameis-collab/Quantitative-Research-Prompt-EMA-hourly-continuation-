# EMA Hourly Continuation — ALEPH/USDT P21_89

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 351 |
| net_profit_factor | 0.3976 |
| net_win_rate | 0.4131 |
| gross_profit_factor | 0.6933 |
| gross_win_rate | 0.4330 |
| sharpe_ratio | -6.2915 |
| sortino_ratio | -2.2329 |
| max_drawdown | 0.7855 |
| cagr | -0.6665 |
| net_avg_win | 35.4065 |
| net_avg_loss | -62.6796 |
| avg_hold_time_bars | 10.3789 |
| exposure | 0.3036 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
