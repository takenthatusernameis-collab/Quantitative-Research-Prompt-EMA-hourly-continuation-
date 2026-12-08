# EMA Hourly Continuation — NATIX/USDT P55_200

**Symbol:** NATIX/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 88 |
| net_profit_factor | 0.8189 |
| net_win_rate | 0.5114 |
| gross_profit_factor | 1.0331 |
| gross_win_rate | 0.5114 |
| sharpe_ratio | -0.7323 |
| sortino_ratio | -0.1331 |
| max_drawdown | 0.1565 |
| cagr | -0.0606 |
| net_avg_win | 82.5028 |
| net_avg_loss | -105.4391 |
| avg_hold_time_bars | 84.3750 |
| exposure | 0.6188 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
