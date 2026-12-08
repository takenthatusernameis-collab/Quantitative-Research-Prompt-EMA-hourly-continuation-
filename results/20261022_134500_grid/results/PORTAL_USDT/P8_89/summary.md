# EMA Hourly Continuation — PORTAL/USDT P8_89

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.5321 |
| net_win_rate | 0.4426 |
| gross_profit_factor | 0.8096 |
| gross_win_rate | 0.4532 |
| sharpe_ratio | -5.6657 |
| sortino_ratio | -2.3201 |
| max_drawdown | 0.7962 |
| cagr | -0.6766 |
| net_avg_win | 43.0263 |
| net_avg_loss | -64.1938 |
| avg_hold_time_bars | 15.8489 |
| exposure | 0.6208 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
