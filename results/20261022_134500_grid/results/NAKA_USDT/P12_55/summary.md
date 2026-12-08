# EMA Hourly Continuation — NAKA/USDT P12_55

**Symbol:** NAKA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 503 |
| net_profit_factor | 0.5091 |
| net_win_rate | 0.4414 |
| gross_profit_factor | 0.9040 |
| gross_win_rate | 0.4732 |
| sharpe_ratio | -6.8932 |
| sortino_ratio | -2.8973 |
| max_drawdown | 0.8796 |
| cagr | -0.7726 |
| net_avg_win | 40.5641 |
| net_avg_loss | -62.9543 |
| avg_hold_time_bars | 9.0696 |
| exposure | 0.3802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
