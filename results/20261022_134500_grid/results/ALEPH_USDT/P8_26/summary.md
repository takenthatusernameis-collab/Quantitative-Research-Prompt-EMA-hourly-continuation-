# EMA Hourly Continuation — ALEPH/USDT P8_26

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 636 |
| net_profit_factor | 0.3529 |
| net_win_rate | 0.4072 |
| gross_profit_factor | 0.7231 |
| gross_win_rate | 0.4418 |
| sharpe_ratio | -10.2411 |
| sortino_ratio | -4.8986 |
| max_drawdown | 0.9688 |
| cagr | -0.9201 |
| net_avg_win | 20.3917 |
| net_avg_loss | -39.7022 |
| avg_hold_time_bars | 5.1305 |
| exposure | 0.2719 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
