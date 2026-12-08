# EMA Hourly Continuation — COW/USDT P89_200

**Symbol:** COW/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 198 |
| net_profit_factor | 0.8578 |
| net_win_rate | 0.5455 |
| gross_profit_factor | 1.2334 |
| gross_win_rate | 0.5505 |
| sharpe_ratio | -0.8606 |
| sortino_ratio | -0.2364 |
| max_drawdown | 0.1936 |
| cagr | -0.1040 |
| net_avg_win | 78.5333 |
| net_avg_loss | -109.8667 |
| avg_hold_time_bars | 13.2020 |
| exposure | 0.2161 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
