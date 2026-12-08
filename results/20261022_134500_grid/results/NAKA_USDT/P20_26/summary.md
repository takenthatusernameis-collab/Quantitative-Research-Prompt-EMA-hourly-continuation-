# EMA Hourly Continuation — NAKA/USDT P20_26

**Symbol:** NAKA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 571 |
| net_profit_factor | 0.2227 |
| net_win_rate | 0.3398 |
| gross_profit_factor | 0.6317 |
| gross_win_rate | 0.3993 |
| sharpe_ratio | -14.1373 |
| sortino_ratio | -6.6353 |
| max_drawdown | 0.9941 |
| cagr | -0.9764 |
| net_avg_win | 14.6827 |
| net_avg_loss | -33.9244 |
| avg_hold_time_bars | 2.8354 |
| exposure | 0.1349 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
