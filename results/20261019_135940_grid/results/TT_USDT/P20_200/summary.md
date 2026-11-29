# EMA Hourly Continuation — TT/USDT P20_200

**Symbol:** TT/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 584 |
| net_profit_factor | 0.4227 |
| net_win_rate | 0.3408 |
| gross_profit_factor | 0.6141 |
| gross_win_rate | 0.3425 |
| sharpe_ratio | -7.3325 |
| sortino_ratio | -2.4732 |
| max_drawdown | 0.9523 |
| cagr | -0.6976 |
| net_avg_win | 34.9900 |
| net_avg_loss | -42.7886 |
| avg_hold_time_bars | 24.0514 |
| exposure | 0.6356 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
