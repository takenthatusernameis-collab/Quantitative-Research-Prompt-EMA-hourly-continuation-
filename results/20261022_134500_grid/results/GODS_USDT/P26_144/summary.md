# EMA Hourly Continuation — GODS/USDT P26_144

**Symbol:** GODS/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 251 |
| net_profit_factor | 0.6380 |
| net_win_rate | 0.4940 |
| gross_profit_factor | 0.9721 |
| gross_win_rate | 0.4980 |
| sharpe_ratio | -2.8977 |
| sortino_ratio | -0.8710 |
| max_drawdown | 0.4372 |
| cagr | -0.3427 |
| net_avg_win | 62.1420 |
| net_avg_loss | -95.1005 |
| avg_hold_time_bars | 19.8127 |
| exposure | 0.4144 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
