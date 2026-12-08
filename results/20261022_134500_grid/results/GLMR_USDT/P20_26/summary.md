# EMA Hourly Continuation — GLMR/USDT P20_26

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 735 |
| net_profit_factor | 0.2367 |
| net_win_rate | 0.3361 |
| gross_profit_factor | 0.7885 |
| gross_win_rate | 0.3850 |
| sharpe_ratio | -15.2778 |
| sortino_ratio | -8.0911 |
| max_drawdown | 0.9971 |
| cagr | -0.9854 |
| net_avg_win | 12.5170 |
| net_avg_loss | -26.7646 |
| avg_hold_time_bars | 2.2680 |
| exposure | 0.1389 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
