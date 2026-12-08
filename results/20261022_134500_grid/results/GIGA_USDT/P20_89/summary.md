# EMA Hourly Continuation — GIGA/USDT P20_89

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 422 |
| net_profit_factor | 0.6060 |
| net_win_rate | 0.4455 |
| gross_profit_factor | 0.8625 |
| gross_win_rate | 0.4502 |
| sharpe_ratio | -4.8625 |
| sortino_ratio | -1.8978 |
| max_drawdown | 0.7178 |
| cagr | -0.5947 |
| net_avg_win | 58.3041 |
| net_avg_loss | -77.2995 |
| avg_hold_time_bars | 10.9858 |
| exposure | 0.3832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
