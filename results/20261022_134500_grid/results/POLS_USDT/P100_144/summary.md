# EMA Hourly Continuation — POLS/USDT P100_144

**Symbol:** POLS/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.2603 |
| net_win_rate | 0.3066 |
| gross_profit_factor | 0.4677 |
| gross_win_rate | 0.3184 |
| sharpe_ratio | -11.1478 |
| sortino_ratio | -4.4614 |
| max_drawdown | 0.9542 |
| cagr | -0.8923 |
| net_avg_win | 25.7944 |
| net_avg_loss | -43.8121 |
| avg_hold_time_bars | 5.2665 |
| exposure | 0.1861 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
