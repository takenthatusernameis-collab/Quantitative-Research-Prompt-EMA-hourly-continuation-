# EMA Hourly Continuation — TLM/USDT P8_100

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 485 |
| net_profit_factor | 0.4548 |
| net_win_rate | 0.4041 |
| gross_profit_factor | 0.7213 |
| gross_win_rate | 0.4227 |
| sharpe_ratio | -6.9506 |
| sortino_ratio | -2.8944 |
| max_drawdown | 0.8567 |
| cagr | -0.7508 |
| net_avg_win | 36.3118 |
| net_avg_loss | -54.1498 |
| avg_hold_time_bars | 14.2639 |
| exposure | 0.5718 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
