# EMA Hourly Continuation — KAIA/USDT P8_55

**Symbol:** KAIA/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 565 |
| net_profit_factor | 0.4382 |
| net_win_rate | 0.4372 |
| gross_profit_factor | 0.8808 |
| gross_win_rate | 0.4637 |
| sharpe_ratio | -7.8164 |
| sortino_ratio | -3.5167 |
| max_drawdown | 0.9128 |
| cagr | -0.8244 |
| net_avg_win | 28.7236 |
| net_avg_loss | -50.9122 |
| avg_hold_time_bars | 10.9451 |
| exposure | 0.5111 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
