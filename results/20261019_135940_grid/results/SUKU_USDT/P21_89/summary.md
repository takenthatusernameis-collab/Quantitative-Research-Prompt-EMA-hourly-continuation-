# EMA Hourly Continuation — SUKU/USDT P21_89

**Symbol:** SUKU/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 685 |
| net_profit_factor | 0.5719 |
| net_win_rate | 0.4365 |
| gross_profit_factor | 0.9340 |
| gross_win_rate | 0.4482 |
| sharpe_ratio | -5.4351 |
| sortino_ratio | -1.9977 |
| max_drawdown | 0.9140 |
| cagr | -0.6196 |
| net_avg_win | 40.7417 |
| net_avg_loss | -55.1784 |
| avg_hold_time_bars | 11.6234 |
| exposure | 0.3619 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
