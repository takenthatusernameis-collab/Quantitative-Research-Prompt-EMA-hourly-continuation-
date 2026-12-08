# EMA Hourly Continuation — TOSHI/USDT P8_34

**Symbol:** TOSHI/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 778 |
| net_profit_factor | 0.5095 |
| net_win_rate | 0.4550 |
| gross_profit_factor | 0.8814 |
| gross_win_rate | 0.4781 |
| sharpe_ratio | -8.3128 |
| sortino_ratio | -4.3726 |
| max_drawdown | 0.9503 |
| cagr | -0.8854 |
| net_avg_win | 27.8668 |
| net_avg_loss | -45.6673 |
| avg_hold_time_bars | 5.3059 |
| exposure | 0.3412 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
