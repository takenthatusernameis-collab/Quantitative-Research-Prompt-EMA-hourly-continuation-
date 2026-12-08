# EMA Hourly Continuation — TLOS/USDT P34_100

**Symbol:** TLOS/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.4408 |
| net_win_rate | 0.4397 |
| gross_profit_factor | 0.9013 |
| gross_win_rate | 0.4655 |
| sharpe_ratio | -5.2522 |
| sortino_ratio | -1.5007 |
| max_drawdown | 0.6650 |
| cagr | -0.5436 |
| net_avg_win | 50.8845 |
| net_avg_loss | -90.5748 |
| avg_hold_time_bars | 12.7845 |
| exposure | 0.2472 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
