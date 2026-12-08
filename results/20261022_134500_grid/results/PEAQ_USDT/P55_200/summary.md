# EMA Hourly Continuation — PEAQ/USDT P55_200

**Symbol:** PEAQ/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 198 |
| net_profit_factor | 0.6815 |
| net_win_rate | 0.4646 |
| gross_profit_factor | 0.8539 |
| gross_win_rate | 0.4646 |
| sharpe_ratio | -2.2243 |
| sortino_ratio | -0.6000 |
| max_drawdown | 0.3440 |
| cagr | -0.2443 |
| net_avg_win | 74.1336 |
| net_avg_loss | -94.4074 |
| avg_hold_time_bars | 20.1818 |
| exposure | 0.3330 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
