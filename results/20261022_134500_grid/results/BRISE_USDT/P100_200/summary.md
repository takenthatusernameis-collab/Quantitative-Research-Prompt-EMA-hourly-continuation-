# EMA Hourly Continuation — BRISE/USDT P100_200

**Symbol:** BRISE/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.2352 |
| net_win_rate | 0.2624 |
| gross_profit_factor | 0.3560 |
| gross_win_rate | 0.2624 |
| sharpe_ratio | -9.0203 |
| sortino_ratio | -2.8458 |
| max_drawdown | 0.8430 |
| cagr | -0.7412 |
| net_avg_win | 37.5669 |
| net_avg_loss | -56.8160 |
| avg_hold_time_bars | 6.9278 |
| exposure | 0.1518 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
