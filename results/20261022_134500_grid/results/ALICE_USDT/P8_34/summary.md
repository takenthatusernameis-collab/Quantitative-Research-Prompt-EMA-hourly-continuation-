# EMA Hourly Continuation — ALICE/USDT P8_34

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 743 |
| net_profit_factor | 0.5230 |
| net_win_rate | 0.4415 |
| gross_profit_factor | 0.9195 |
| gross_win_rate | 0.4603 |
| sharpe_ratio | -8.5171 |
| sortino_ratio | -4.4130 |
| max_drawdown | 0.9522 |
| cagr | -0.8860 |
| net_avg_win | 31.7170 |
| net_avg_loss | -47.9331 |
| avg_hold_time_bars | 5.6635 |
| exposure | 0.3507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
