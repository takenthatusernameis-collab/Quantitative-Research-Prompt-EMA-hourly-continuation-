# EMA Hourly Continuation — DRIFT/USDT P50_55

**Symbol:** DRIFT/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.2688 |
| net_win_rate | 0.3399 |
| gross_profit_factor | 0.7106 |
| gross_win_rate | 0.4010 |
| sharpe_ratio | -10.8506 |
| sortino_ratio | -4.3294 |
| max_drawdown | 0.9524 |
| cagr | -0.8905 |
| net_avg_win | 25.1699 |
| net_avg_loss | -48.2041 |
| avg_hold_time_bars | 2.2910 |
| exposure | 0.0781 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
