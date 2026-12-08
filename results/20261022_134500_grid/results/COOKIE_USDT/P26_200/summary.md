# EMA Hourly Continuation — COOKIE/USDT P26_200

**Symbol:** COOKIE/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.5445 |
| net_win_rate | 0.4097 |
| gross_profit_factor | 0.7732 |
| gross_win_rate | 0.4273 |
| sharpe_ratio | -4.0163 |
| sortino_ratio | -1.1450 |
| max_drawdown | 0.5323 |
| cagr | -0.4212 |
| net_avg_win | 67.7551 |
| net_avg_loss | -86.3674 |
| avg_hold_time_bars | 27.3172 |
| exposure | 0.5168 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
