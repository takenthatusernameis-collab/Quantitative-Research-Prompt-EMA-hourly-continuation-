# EMA Hourly Continuation — DRIFT/USDT P50_200

**Symbol:** DRIFT/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 161 |
| net_profit_factor | 0.7135 |
| net_win_rate | 0.4969 |
| gross_profit_factor | 0.9818 |
| gross_win_rate | 0.4969 |
| sharpe_ratio | -1.8020 |
| sortino_ratio | -0.4386 |
| max_drawdown | 0.3299 |
| cagr | -0.1875 |
| net_avg_win | 77.0371 |
| net_avg_loss | -106.6450 |
| avg_hold_time_bars | 36.7019 |
| exposure | 0.4924 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
