# EMA Hourly Continuation — BANANA/USDT P20_144

**Symbol:** BANANA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.7086 |
| net_win_rate | 0.4965 |
| gross_profit_factor | 1.0067 |
| gross_win_rate | 0.5035 |
| sharpe_ratio | -2.4306 |
| sortino_ratio | -0.7796 |
| max_drawdown | 0.4529 |
| cagr | -0.3072 |
| net_avg_win | 69.0604 |
| net_avg_loss | -96.0891 |
| avg_hold_time_bars | 23.0142 |
| exposure | 0.5365 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
