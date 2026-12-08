# EMA Hourly Continuation — GRASS/USDT P21_89

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.6790 |
| net_win_rate | 0.4835 |
| gross_profit_factor | 0.9797 |
| gross_win_rate | 0.4937 |
| sharpe_ratio | -3.2366 |
| sortino_ratio | -1.2321 |
| max_drawdown | 0.5591 |
| cagr | -0.4394 |
| net_avg_win | 60.6193 |
| net_avg_loss | -83.5914 |
| avg_hold_time_bars | 12.2937 |
| exposure | 0.4047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
