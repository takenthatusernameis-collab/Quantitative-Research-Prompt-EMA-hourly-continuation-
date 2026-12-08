# EMA Hourly Continuation — QTUM/USDT P50_200

**Symbol:** QTUM/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 173 |
| net_profit_factor | 0.5958 |
| net_win_rate | 0.4740 |
| gross_profit_factor | 0.9490 |
| gross_win_rate | 0.4855 |
| sharpe_ratio | -2.8695 |
| sortino_ratio | -0.7210 |
| max_drawdown | 0.3866 |
| cagr | -0.2937 |
| net_avg_win | 68.1143 |
| net_avg_loss | -103.0180 |
| avg_hold_time_bars | 35.5202 |
| exposure | 0.5121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
