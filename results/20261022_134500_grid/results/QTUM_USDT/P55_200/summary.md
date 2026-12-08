# EMA Hourly Continuation — QTUM/USDT P55_200

**Symbol:** QTUM/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 171 |
| net_profit_factor | 0.6035 |
| net_win_rate | 0.4737 |
| gross_profit_factor | 0.9696 |
| gross_win_rate | 0.4854 |
| sharpe_ratio | -2.9332 |
| sortino_ratio | -0.7316 |
| max_drawdown | 0.3936 |
| cagr | -0.2970 |
| net_avg_win | 71.9473 |
| net_avg_loss | -107.2962 |
| avg_hold_time_bars | 34.8596 |
| exposure | 0.4968 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
