# EMA Hourly Continuation — DRIFT/USDT P12_55

**Symbol:** DRIFT/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 528 |
| net_profit_factor | 0.5655 |
| net_win_rate | 0.4470 |
| gross_profit_factor | 0.8692 |
| gross_win_rate | 0.4640 |
| sharpe_ratio | -5.6504 |
| sortino_ratio | -2.4699 |
| max_drawdown | 0.8385 |
| cagr | -0.6955 |
| net_avg_win | 44.3375 |
| net_avg_loss | -63.3634 |
| avg_hold_time_bars | 8.5701 |
| exposure | 0.3771 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
