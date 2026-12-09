# EMA Hourly Continuation — MAPO/USDT P12_21

**Symbol:** MAPO/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 717 |
| net_profit_factor | 0.0851 |
| net_win_rate | 0.2022 |
| gross_profit_factor | 0.6591 |
| gross_win_rate | 0.2678 |
| sharpe_ratio | -22.8841 |
| sortino_ratio | -13.6647 |
| max_drawdown | 1.0000 |
| cagr | -0.9996 |
| net_avg_win | 6.4136 |
| net_avg_loss | -19.1080 |
| avg_hold_time_bars | 3.5523 |
| exposure | 0.2122 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
