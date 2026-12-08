# EMA Hourly Continuation — QTUM/USDT P50_144

**Symbol:** QTUM/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 235 |
| net_profit_factor | 0.5233 |
| net_win_rate | 0.4511 |
| gross_profit_factor | 0.8697 |
| gross_win_rate | 0.4681 |
| sharpe_ratio | -3.9915 |
| sortino_ratio | -1.1777 |
| max_drawdown | 0.5331 |
| cagr | -0.4243 |
| net_avg_win | 54.9506 |
| net_avg_loss | -86.2902 |
| avg_hold_time_bars | 16.1787 |
| exposure | 0.3168 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
