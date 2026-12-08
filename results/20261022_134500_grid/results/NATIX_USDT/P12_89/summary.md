# EMA Hourly Continuation — NATIX/USDT P12_89

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.4668 |
| net_win_rate | 0.4044 |
| gross_profit_factor | 0.7405 |
| gross_win_rate | 0.4111 |
| sharpe_ratio | -6.6469 |
| sortino_ratio | -2.6733 |
| max_drawdown | 0.8362 |
| cagr | -0.7258 |
| net_avg_win | 39.9229 |
| net_avg_loss | -58.0829 |
| avg_hold_time_bars | 12.2044 |
| exposure | 0.4577 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
