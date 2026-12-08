# EMA Hourly Continuation — VERONA/USDT P20_200

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.5441 |
| net_win_rate | 0.4177 |
| gross_profit_factor | 0.7314 |
| gross_win_rate | 0.4177 |
| sharpe_ratio | -4.0693 |
| sortino_ratio | -1.2174 |
| max_drawdown | 0.5505 |
| cagr | -0.4360 |
| net_avg_win | 62.3818 |
| net_avg_loss | -82.2324 |
| avg_hold_time_bars | 26.1606 |
| exposure | 0.5428 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
