# EMA Hourly Continuation — NAKA/USDT P55_89

**Symbol:** NAKA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.4787 |
| net_win_rate | 0.4365 |
| gross_profit_factor | 0.9888 |
| gross_win_rate | 0.4799 |
| sharpe_ratio | -6.6644 |
| sortino_ratio | -2.2496 |
| max_drawdown | 0.8141 |
| cagr | -0.6966 |
| net_avg_win | 52.4086 |
| net_avg_loss | -84.8221 |
| avg_hold_time_bars | 5.0062 |
| exposure | 0.1348 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
