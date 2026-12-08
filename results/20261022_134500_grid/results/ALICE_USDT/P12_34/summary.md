# EMA Hourly Continuation — ALICE/USDT P12_34

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 686 |
| net_profit_factor | 0.4760 |
| net_win_rate | 0.4111 |
| gross_profit_factor | 0.9128 |
| gross_win_rate | 0.4461 |
| sharpe_ratio | -9.5393 |
| sortino_ratio | -4.7842 |
| max_drawdown | 0.9604 |
| cagr | -0.9032 |
| net_avg_win | 30.9028 |
| net_avg_loss | -45.3127 |
| avg_hold_time_bars | 4.4504 |
| exposure | 0.2544 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
