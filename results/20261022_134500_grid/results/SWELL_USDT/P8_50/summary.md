# EMA Hourly Continuation — SWELL/USDT P8_50

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 647 |
| net_profit_factor | 0.4773 |
| net_win_rate | 0.3910 |
| gross_profit_factor | 0.7616 |
| gross_win_rate | 0.4003 |
| sharpe_ratio | -9.1986 |
| sortino_ratio | -4.4278 |
| max_drawdown | 0.9539 |
| cagr | -0.8862 |
| net_avg_win | 34.2490 |
| net_avg_loss | -46.0794 |
| avg_hold_time_bars | 7.7125 |
| exposure | 0.4158 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
