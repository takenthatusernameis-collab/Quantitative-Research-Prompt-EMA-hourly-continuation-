# EMA Hourly Continuation — WILD/USDT P8_89

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 134 |
| net_profit_factor | 0.6165 |
| net_win_rate | 0.4403 |
| gross_profit_factor | 0.8432 |
| gross_win_rate | 0.4478 |
| sharpe_ratio | -2.3996 |
| sortino_ratio | -0.5311 |
| max_drawdown | 0.3102 |
| cagr | -0.2157 |
| net_avg_win | 77.1304 |
| net_avg_loss | -98.4156 |
| avg_hold_time_bars | 76.1269 |
| exposure | 0.8501 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
