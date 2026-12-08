# EMA Hourly Continuation — GODS/USDT P144_200

**Symbol:** GODS/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 188 |
| net_profit_factor | 0.5001 |
| net_win_rate | 0.4787 |
| gross_profit_factor | 0.9217 |
| gross_win_rate | 0.4894 |
| sharpe_ratio | -3.5584 |
| sortino_ratio | -0.9478 |
| max_drawdown | 0.4708 |
| cagr | -0.3556 |
| net_avg_win | 50.2660 |
| net_avg_loss | -92.3093 |
| avg_hold_time_bars | 6.2447 |
| exposure | 0.0978 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
