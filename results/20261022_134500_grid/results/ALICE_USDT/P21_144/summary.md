# EMA Hourly Continuation — ALICE/USDT P21_144

**Symbol:** ALICE/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 359 |
| net_profit_factor | 0.6206 |
| net_win_rate | 0.4652 |
| gross_profit_factor | 0.9087 |
| gross_win_rate | 0.4791 |
| sharpe_ratio | -3.7201 |
| sortino_ratio | -1.3481 |
| max_drawdown | 0.5881 |
| cagr | -0.4683 |
| net_avg_win | 56.7246 |
| net_avg_loss | -79.4993 |
| avg_hold_time_bars | 15.1755 |
| exposure | 0.4540 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
