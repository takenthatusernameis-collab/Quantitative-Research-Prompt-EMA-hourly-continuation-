# EMA Hourly Continuation — LUMIA/USDT P8_34

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 588 |
| net_profit_factor | 0.5396 |
| net_win_rate | 0.4660 |
| gross_profit_factor | 0.8750 |
| gross_win_rate | 0.4711 |
| sharpe_ratio | -5.8318 |
| sortino_ratio | -2.6904 |
| max_drawdown | 0.8331 |
| cagr | -0.7212 |
| net_avg_win | 35.4397 |
| net_avg_loss | -57.3149 |
| avg_hold_time_bars | 9.9643 |
| exposure | 0.4843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
