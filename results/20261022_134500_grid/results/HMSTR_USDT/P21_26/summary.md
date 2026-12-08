# EMA Hourly Continuation — HMSTR/USDT P21_26

**Symbol:** HMSTR/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 688 |
| net_profit_factor | 0.1488 |
| net_win_rate | 0.3067 |
| gross_profit_factor | 0.4570 |
| gross_win_rate | 0.3459 |
| sharpe_ratio | -17.3205 |
| sortino_ratio | -9.1102 |
| max_drawdown | 0.9991 |
| cagr | -0.9939 |
| net_avg_win | 8.2777 |
| net_avg_loss | -24.6066 |
| avg_hold_time_bars | 1.9302 |
| exposure | 0.1107 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
