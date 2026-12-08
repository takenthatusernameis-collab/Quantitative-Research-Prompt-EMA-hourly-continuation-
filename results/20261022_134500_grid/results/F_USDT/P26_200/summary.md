# EMA Hourly Continuation — F/USDT P26_200

**Symbol:** F/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.6166 |
| net_win_rate | 0.4496 |
| gross_profit_factor | 0.8667 |
| gross_win_rate | 0.4580 |
| sharpe_ratio | -3.2827 |
| sortino_ratio | -0.9692 |
| max_drawdown | 0.4621 |
| cagr | -0.3641 |
| net_avg_win | 69.4584 |
| net_avg_loss | -92.0079 |
| avg_hold_time_bars | 28.2689 |
| exposure | 0.5607 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
