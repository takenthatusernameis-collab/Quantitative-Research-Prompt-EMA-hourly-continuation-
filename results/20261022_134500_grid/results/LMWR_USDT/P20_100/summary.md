# EMA Hourly Continuation — LMWR/USDT P20_100

**Symbol:** LMWR/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.4534 |
| net_win_rate | 0.4361 |
| gross_profit_factor | 0.7928 |
| gross_win_rate | 0.4493 |
| sharpe_ratio | -6.6055 |
| sortino_ratio | -2.6614 |
| max_drawdown | 0.8433 |
| cagr | -0.7303 |
| net_avg_win | 34.9386 |
| net_avg_loss | -59.5951 |
| avg_hold_time_bars | 12.2423 |
| exposure | 0.4632 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
