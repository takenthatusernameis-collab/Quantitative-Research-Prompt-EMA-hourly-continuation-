# EMA Hourly Continuation — KAIA/USDT P26_144

**Symbol:** KAIA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 290 |
| net_profit_factor | 0.4503 |
| net_win_rate | 0.4448 |
| gross_profit_factor | 0.8400 |
| gross_win_rate | 0.4586 |
| sharpe_ratio | -5.4149 |
| sortino_ratio | -1.7537 |
| max_drawdown | 0.7147 |
| cagr | -0.5802 |
| net_avg_win | 44.3540 |
| net_avg_loss | -78.9195 |
| avg_hold_time_bars | 20.9897 |
| exposure | 0.5031 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
