# EMA Hourly Continuation — LMWR/USDT P8_26

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 897 |
| net_profit_factor | 0.3769 |
| net_win_rate | 0.3701 |
| gross_profit_factor | 0.7548 |
| gross_win_rate | 0.3902 |
| sharpe_ratio | -14.2877 |
| sortino_ratio | -8.1800 |
| max_drawdown | 0.9969 |
| cagr | -0.9851 |
| net_avg_win | 18.1642 |
| net_avg_loss | -28.3170 |
| avg_hold_time_bars | 4.0457 |
| exposure | 0.3024 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
