# EMA Hourly Continuation — KAIA/USDT P8_20

**Symbol:** KAIA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 847 |
| net_profit_factor | 0.3197 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.9452 |
| gross_win_rate | 0.4581 |
| sharpe_ratio | -13.1017 |
| sortino_ratio | -7.3457 |
| max_drawdown | 0.9944 |
| cagr | -0.9763 |
| net_avg_win | 13.2736 |
| net_avg_loss | -29.5259 |
| avg_hold_time_bars | 3.6128 |
| exposure | 0.2529 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
