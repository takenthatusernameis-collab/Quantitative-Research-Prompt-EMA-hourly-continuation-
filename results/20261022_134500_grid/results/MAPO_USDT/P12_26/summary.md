# EMA Hourly Continuation — MAPO/USDT P12_26

**Symbol:** MAPO/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 657 |
| net_profit_factor | 0.1235 |
| net_win_rate | 0.2253 |
| gross_profit_factor | 0.7278 |
| gross_win_rate | 0.2953 |
| sharpe_ratio | -20.2802 |
| sortino_ratio | -11.0995 |
| max_drawdown | 0.9998 |
| cagr | -0.9984 |
| net_avg_win | 9.5180 |
| net_avg_loss | -22.4109 |
| avg_hold_time_bars | 4.8037 |
| exposure | 0.2630 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
