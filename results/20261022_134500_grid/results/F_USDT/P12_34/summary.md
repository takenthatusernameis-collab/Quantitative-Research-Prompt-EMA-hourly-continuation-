# EMA Hourly Continuation — F/USDT P12_34

**Symbol:** F/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 694 |
| net_profit_factor | 0.4966 |
| net_win_rate | 0.4568 |
| gross_profit_factor | 0.9611 |
| gross_win_rate | 0.4841 |
| sharpe_ratio | -8.6360 |
| sortino_ratio | -4.3291 |
| max_drawdown | 0.9511 |
| cagr | -0.8847 |
| net_avg_win | 29.5001 |
| net_avg_loss | -49.9540 |
| avg_hold_time_bars | 4.7305 |
| exposure | 0.2736 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
