# EMA Hourly Continuation — HEART/USDT P8_26

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1236 |
| net_profit_factor | 0.4050 |
| net_win_rate | 0.3964 |
| gross_profit_factor | 0.7407 |
| gross_win_rate | 0.4110 |
| sharpe_ratio | -10.5291 |
| sortino_ratio | -5.2032 |
| max_drawdown | 0.9988 |
| cagr | -0.9289 |
| net_avg_win | 13.8742 |
| net_avg_loss | -22.5004 |
| avg_hold_time_bars | 5.1246 |
| exposure | 0.2879 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
