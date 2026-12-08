# EMA Hourly Continuation — COOKIE/USDT P55_89

**Symbol:** COOKIE/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.4909 |
| net_win_rate | 0.4474 |
| gross_profit_factor | 0.8466 |
| gross_win_rate | 0.4528 |
| sharpe_ratio | -5.9516 |
| sortino_ratio | -2.1852 |
| max_drawdown | 0.7667 |
| cagr | -0.6544 |
| net_avg_win | 44.5420 |
| net_avg_loss | -73.4690 |
| avg_hold_time_bars | 4.7062 |
| exposure | 0.1455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
