# EMA Hourly Continuation — LYX/USDT P8_21

**Symbol:** LYX/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1031 |
| net_profit_factor | 0.2780 |
| net_win_rate | 0.3162 |
| gross_profit_factor | 0.5447 |
| gross_win_rate | 0.3298 |
| sharpe_ratio | -17.4885 |
| sortino_ratio | -10.7283 |
| max_drawdown | 0.9995 |
| cagr | -0.9961 |
| net_avg_win | 11.8027 |
| net_avg_loss | -19.6350 |
| avg_hold_time_bars | 2.9534 |
| exposure | 0.2537 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
