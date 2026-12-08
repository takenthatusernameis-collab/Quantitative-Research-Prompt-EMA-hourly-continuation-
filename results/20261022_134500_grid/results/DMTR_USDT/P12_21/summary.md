# EMA Hourly Continuation — DMTR/USDT P12_21

**Symbol:** DMTR/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 637 |
| net_profit_factor | 0.2845 |
| net_win_rate | 0.3815 |
| gross_profit_factor | 0.7154 |
| gross_win_rate | 0.4192 |
| sharpe_ratio | -12.1138 |
| sortino_ratio | -5.9139 |
| max_drawdown | 0.9842 |
| cagr | -0.9510 |
| net_avg_win | 16.0998 |
| net_avg_loss | -34.9026 |
| avg_hold_time_bars | 2.9215 |
| exposure | 0.1551 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
