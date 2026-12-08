# EMA Hourly Continuation — TLOS/USDT P8_50

**Symbol:** TLOS/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 466 |
| net_profit_factor | 0.4235 |
| net_win_rate | 0.4528 |
| gross_profit_factor | 0.9437 |
| gross_win_rate | 0.4914 |
| sharpe_ratio | -7.3008 |
| sortino_ratio | -2.9489 |
| max_drawdown | 0.8843 |
| cagr | -0.7893 |
| net_avg_win | 30.6905 |
| net_avg_loss | -59.9657 |
| avg_hold_time_bars | 11.8648 |
| exposure | 0.4607 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
