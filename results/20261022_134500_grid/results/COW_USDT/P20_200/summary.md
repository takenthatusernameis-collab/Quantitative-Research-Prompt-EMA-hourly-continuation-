# EMA Hourly Continuation — COW/USDT P20_200

**Symbol:** COW/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 195 |
| net_profit_factor | 0.8452 |
| net_win_rate | 0.5231 |
| gross_profit_factor | 1.0976 |
| gross_win_rate | 0.5231 |
| sharpe_ratio | -0.9224 |
| sortino_ratio | -0.2486 |
| max_drawdown | 0.2197 |
| cagr | -0.1103 |
| net_avg_win | 79.7208 |
| net_avg_loss | -103.4556 |
| avg_hold_time_bars | 38.6872 |
| exposure | 0.6236 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
