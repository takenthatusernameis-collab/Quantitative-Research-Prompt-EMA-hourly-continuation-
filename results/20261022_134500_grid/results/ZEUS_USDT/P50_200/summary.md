# EMA Hourly Continuation — ZEUS/USDT P50_200

**Symbol:** ZEUS/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.5171 |
| net_win_rate | 0.3713 |
| gross_profit_factor | 0.6820 |
| gross_win_rate | 0.3713 |
| sharpe_ratio | -6.3492 |
| sortino_ratio | -2.2281 |
| max_drawdown | 0.7825 |
| cagr | -0.6556 |
| net_avg_win | 64.7280 |
| net_avg_loss | -73.9441 |
| avg_hold_time_bars | 13.9737 |
| exposure | 0.3982 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
