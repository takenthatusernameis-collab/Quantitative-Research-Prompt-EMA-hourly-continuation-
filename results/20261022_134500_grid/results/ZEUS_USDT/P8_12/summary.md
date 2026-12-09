# EMA Hourly Continuation — ZEUS/USDT P8_12

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1257 |
| net_profit_factor | 0.2507 |
| net_win_rate | 0.2912 |
| gross_profit_factor | 0.6289 |
| gross_win_rate | 0.3126 |
| sharpe_ratio | -21.7627 |
| sortino_ratio | -14.8983 |
| max_drawdown | 1.0000 |
| cagr | -0.9995 |
| net_avg_win | 9.1420 |
| net_avg_loss | -14.9784 |
| avg_hold_time_bars | 1.7772 |
| exposure | 0.1862 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
