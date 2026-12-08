# EMA Hourly Continuation — DRIFT/USDT P8_89

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.6403 |
| net_win_rate | 0.4548 |
| gross_profit_factor | 0.8896 |
| gross_win_rate | 0.4630 |
| sharpe_ratio | -3.8865 |
| sortino_ratio | -1.4183 |
| max_drawdown | 0.6404 |
| cagr | -0.4881 |
| net_avg_win | 64.3767 |
| net_avg_loss | -83.8705 |
| avg_hold_time_bars | 21.0904 |
| exposure | 0.6415 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
