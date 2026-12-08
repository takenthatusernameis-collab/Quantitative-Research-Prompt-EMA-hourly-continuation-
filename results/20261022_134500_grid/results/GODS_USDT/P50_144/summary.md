# EMA Hourly Continuation — GODS/USDT P50_144

**Symbol:** GODS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.4759 |
| net_win_rate | 0.4476 |
| gross_profit_factor | 0.8194 |
| gross_win_rate | 0.4637 |
| sharpe_ratio | -4.5701 |
| sortino_ratio | -1.3650 |
| max_drawdown | 0.6084 |
| cagr | -0.4901 |
| net_avg_win | 49.2908 |
| net_avg_loss | -83.9165 |
| avg_hold_time_bars | 13.6976 |
| exposure | 0.2831 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
