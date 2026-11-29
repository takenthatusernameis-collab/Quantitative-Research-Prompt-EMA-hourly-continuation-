# EMA Hourly Continuation — HEART/USDT P8_200

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.7171 |
| net_win_rate | 0.4896 |
| gross_profit_factor | 0.9404 |
| gross_win_rate | 0.4931 |
| sharpe_ratio | -1.5607 |
| sortino_ratio | -0.3724 |
| max_drawdown | 0.4106 |
| cagr | -0.1631 |
| net_avg_win | 64.8332 |
| net_avg_loss | -86.7167 |
| avg_hold_time_bars | 62.5799 |
| exposure | 0.8192 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
