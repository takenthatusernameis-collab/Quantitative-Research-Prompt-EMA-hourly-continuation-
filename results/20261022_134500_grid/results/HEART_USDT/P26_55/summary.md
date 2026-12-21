# EMA Hourly Continuation — HEART/USDT P26_55

**Symbol:** HEART/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 711 |
| net_profit_factor | 0.4673 |
| net_win_rate | 0.4177 |
| gross_profit_factor | 0.7751 |
| gross_win_rate | 0.4262 |
| sharpe_ratio | -7.0789 |
| sortino_ratio | -2.6517 |
| max_drawdown | 0.9657 |
| cagr | -0.7361 |
| net_avg_win | 28.4905 |
| net_avg_loss | -43.7419 |
| avg_hold_time_bars | 5.3038 |
| exposure | 0.1714 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
