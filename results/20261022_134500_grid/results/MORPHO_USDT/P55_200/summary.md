# EMA Hourly Continuation — MORPHO/USDT P55_200

**Symbol:** MORPHO/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.6282 |
| net_win_rate | 0.4874 |
| gross_profit_factor | 0.9217 |
| gross_win_rate | 0.4916 |
| sharpe_ratio | -2.7115 |
| sortino_ratio | -0.7981 |
| max_drawdown | 0.4376 |
| cagr | -0.3162 |
| net_avg_win | 59.1209 |
| net_avg_loss | -89.4842 |
| avg_hold_time_bars | 17.3403 |
| exposure | 0.3439 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
