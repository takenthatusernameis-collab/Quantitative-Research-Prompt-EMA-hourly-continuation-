# EMA Hourly Continuation — QTUM/USDT P55_100

**Symbol:** QTUM/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.4530 |
| net_win_rate | 0.4420 |
| gross_profit_factor | 0.8794 |
| gross_win_rate | 0.4565 |
| sharpe_ratio | -5.5648 |
| sortino_ratio | -1.7842 |
| max_drawdown | 0.6962 |
| cagr | -0.5753 |
| net_avg_win | 46.8712 |
| net_avg_loss | -81.9761 |
| avg_hold_time_bars | 9.9928 |
| exposure | 0.2298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
