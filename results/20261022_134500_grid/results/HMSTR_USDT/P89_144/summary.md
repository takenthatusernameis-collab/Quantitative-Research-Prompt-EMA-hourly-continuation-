# EMA Hourly Continuation — HMSTR/USDT P89_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.4715 |
| net_win_rate | 0.4530 |
| gross_profit_factor | 0.8159 |
| gross_win_rate | 0.4597 |
| sharpe_ratio | -5.1143 |
| sortino_ratio | -1.7053 |
| max_drawdown | 0.6687 |
| cagr | -0.5536 |
| net_avg_win | 44.1880 |
| net_avg_loss | -77.6214 |
| avg_hold_time_bars | 4.4262 |
| exposure | 0.1099 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
