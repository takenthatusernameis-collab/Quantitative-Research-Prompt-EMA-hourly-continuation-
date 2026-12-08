# EMA Hourly Continuation — LUMIA/USDT P20_55

**Symbol:** LUMIA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 438 |
| net_profit_factor | 0.5453 |
| net_win_rate | 0.4680 |
| gross_profit_factor | 0.8795 |
| gross_win_rate | 0.4795 |
| sharpe_ratio | -4.6964 |
| sortino_ratio | -1.8746 |
| max_drawdown | 0.7308 |
| cagr | -0.5872 |
| net_avg_win | 41.2713 |
| net_avg_loss | -66.5843 |
| avg_hold_time_bars | 11.4703 |
| exposure | 0.4152 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
