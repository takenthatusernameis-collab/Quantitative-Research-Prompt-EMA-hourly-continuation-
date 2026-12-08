# EMA Hourly Continuation — FORT/USDT P144_200

**Symbol:** FORT/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.3765 |
| net_win_rate | 0.3874 |
| gross_profit_factor | 0.6652 |
| gross_win_rate | 0.3964 |
| sharpe_ratio | -5.9756 |
| sortino_ratio | -1.6945 |
| max_drawdown | 0.6882 |
| cagr | -0.5700 |
| net_avg_win | 48.3211 |
| net_avg_loss | -81.1589 |
| avg_hold_time_bars | 7.8964 |
| exposure | 0.1449 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
