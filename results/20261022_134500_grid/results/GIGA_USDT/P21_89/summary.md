# EMA Hourly Continuation — GIGA/USDT P21_89

**Symbol:** GIGA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.5886 |
| net_win_rate | 0.4351 |
| gross_profit_factor | 0.8274 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -5.1128 |
| sortino_ratio | -1.9825 |
| max_drawdown | 0.7315 |
| cagr | -0.6091 |
| net_avg_win | 57.4438 |
| net_avg_loss | -75.1673 |
| avg_hold_time_bars | 11.0938 |
| exposure | 0.3814 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
