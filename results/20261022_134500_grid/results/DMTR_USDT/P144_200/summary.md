# EMA Hourly Continuation — DMTR/USDT P144_200

**Symbol:** DMTR/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 172 |
| net_profit_factor | 0.5754 |
| net_win_rate | 0.4826 |
| gross_profit_factor | 0.9958 |
| gross_win_rate | 0.4942 |
| sharpe_ratio | -3.1576 |
| sortino_ratio | -0.7820 |
| max_drawdown | 0.4643 |
| cagr | -0.3247 |
| net_avg_win | 67.9292 |
| net_avg_loss | -110.0872 |
| avg_hold_time_bars | 5.1977 |
| exposure | 0.0745 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
