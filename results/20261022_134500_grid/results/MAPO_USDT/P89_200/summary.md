# EMA Hourly Continuation — MAPO/USDT P89_200

**Symbol:** MAPO/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 169 |
| net_profit_factor | 0.3851 |
| net_win_rate | 0.3964 |
| gross_profit_factor | 0.7021 |
| gross_win_rate | 0.4083 |
| sharpe_ratio | -4.9896 |
| sortino_ratio | -1.2356 |
| max_drawdown | 0.5833 |
| cagr | -0.4587 |
| net_avg_win | 53.1369 |
| net_avg_loss | -90.6446 |
| avg_hold_time_bars | 16.6450 |
| exposure | 0.2344 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
