# EMA Hourly Continuation — MBL/USDT P50_100

**Symbol:** MBL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 402 |
| net_profit_factor | 0.2443 |
| net_win_rate | 0.3284 |
| gross_profit_factor | 0.5795 |
| gross_win_rate | 0.3507 |
| sharpe_ratio | -10.6897 |
| sortino_ratio | -4.1273 |
| max_drawdown | 0.9459 |
| cagr | -0.8775 |
| net_avg_win | 23.1413 |
| net_avg_loss | -46.3117 |
| avg_hold_time_bars | 8.9627 |
| exposure | 0.2978 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
