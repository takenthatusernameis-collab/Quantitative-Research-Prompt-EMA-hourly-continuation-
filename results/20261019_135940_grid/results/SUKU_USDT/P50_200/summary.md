# EMA Hourly Continuation — SUKU/USDT P50_200

**Symbol:** SUKU/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 456 |
| net_profit_factor | 0.5655 |
| net_win_rate | 0.4123 |
| gross_profit_factor | 0.8133 |
| gross_win_rate | 0.4211 |
| sharpe_ratio | -4.5636 |
| sortino_ratio | -1.3724 |
| max_drawdown | 0.8094 |
| cagr | -0.4761 |
| net_avg_win | 55.5673 |
| net_avg_loss | -68.9328 |
| avg_hold_time_bars | 17.3048 |
| exposure | 0.3587 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
