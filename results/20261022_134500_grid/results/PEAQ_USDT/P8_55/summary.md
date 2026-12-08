# EMA Hourly Continuation — PEAQ/USDT P8_55

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 568 |
| net_profit_factor | 0.5842 |
| net_win_rate | 0.4560 |
| gross_profit_factor | 0.8459 |
| gross_win_rate | 0.4613 |
| sharpe_ratio | -5.3783 |
| sortino_ratio | -2.4348 |
| max_drawdown | 0.8161 |
| cagr | -0.6883 |
| net_avg_win | 43.2569 |
| net_avg_loss | -62.0634 |
| avg_hold_time_bars | 10.5651 |
| exposure | 0.5001 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
