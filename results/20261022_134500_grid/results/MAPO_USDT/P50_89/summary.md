# EMA Hourly Continuation — MAPO/USDT P50_89

**Symbol:** MAPO/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 302 |
| net_profit_factor | 0.2084 |
| net_win_rate | 0.3113 |
| gross_profit_factor | 0.6122 |
| gross_win_rate | 0.3311 |
| sharpe_ratio | -10.7542 |
| sortino_ratio | -3.7054 |
| max_drawdown | 0.9375 |
| cagr | -0.8641 |
| net_avg_win | 26.1870 |
| net_avg_loss | -56.7868 |
| avg_hold_time_bars | 6.7450 |
| exposure | 0.1698 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
