# EMA Hourly Continuation — QTUM/USDT P34_144

**Symbol:** QTUM/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 226 |
| net_profit_factor | 0.5324 |
| net_win_rate | 0.4469 |
| gross_profit_factor | 0.8357 |
| gross_win_rate | 0.4602 |
| sharpe_ratio | -3.7441 |
| sortino_ratio | -1.0708 |
| max_drawdown | 0.5214 |
| cagr | -0.4016 |
| net_avg_win | 56.9322 |
| net_avg_loss | -86.4066 |
| avg_hold_time_bars | 25.4159 |
| exposure | 0.4787 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
