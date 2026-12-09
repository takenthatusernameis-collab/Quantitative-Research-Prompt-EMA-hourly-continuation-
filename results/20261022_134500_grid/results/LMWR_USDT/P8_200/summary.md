# EMA Hourly Continuation — LMWR/USDT P8_200

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.4942 |
| net_win_rate | 0.4127 |
| gross_profit_factor | 0.7158 |
| gross_win_rate | 0.4190 |
| sharpe_ratio | -5.3173 |
| sortino_ratio | -1.7884 |
| max_drawdown | 0.7145 |
| cagr | -0.5762 |
| net_avg_win | 51.9679 |
| net_avg_loss | -73.8918 |
| avg_hold_time_bars | 28.5651 |
| exposure | 0.7498 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
