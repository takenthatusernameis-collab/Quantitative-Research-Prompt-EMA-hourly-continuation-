# EMA Hourly Continuation — SWELL/USDT P20_89

**Symbol:** SWELL/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 465 |
| net_profit_factor | 0.5447 |
| net_win_rate | 0.4301 |
| gross_profit_factor | 0.7991 |
| gross_win_rate | 0.4344 |
| sharpe_ratio | -6.0459 |
| sortino_ratio | -2.4736 |
| max_drawdown | 0.8297 |
| cagr | -0.6978 |
| net_avg_win | 48.2072 |
| net_avg_loss | -66.7930 |
| avg_hold_time_bars | 9.4323 |
| exposure | 0.3655 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
