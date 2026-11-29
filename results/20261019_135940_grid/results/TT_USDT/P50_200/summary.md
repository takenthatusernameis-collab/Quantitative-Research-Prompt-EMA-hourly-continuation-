# EMA Hourly Continuation — TT/USDT P50_200

**Symbol:** TT/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 549 |
| net_profit_factor | 0.3555 |
| net_win_rate | 0.3169 |
| gross_profit_factor | 0.5529 |
| gross_win_rate | 0.3188 |
| sharpe_ratio | -7.9379 |
| sortino_ratio | -2.6109 |
| max_drawdown | 0.9595 |
| cagr | -0.7165 |
| net_avg_win | 30.3835 |
| net_avg_loss | -39.6551 |
| avg_hold_time_bars | 19.2186 |
| exposure | 0.4774 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
