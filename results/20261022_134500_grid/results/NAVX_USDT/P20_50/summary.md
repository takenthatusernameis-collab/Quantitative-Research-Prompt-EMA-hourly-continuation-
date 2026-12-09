# EMA Hourly Continuation — NAVX/USDT P20_50

**Symbol:** NAVX/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 534 |
| net_profit_factor | 0.3828 |
| net_win_rate | 0.3783 |
| gross_profit_factor | 0.6605 |
| gross_win_rate | 0.3914 |
| sharpe_ratio | -9.4034 |
| sortino_ratio | -4.1598 |
| max_drawdown | 0.9429 |
| cagr | -0.8705 |
| net_avg_win | 28.8318 |
| net_avg_loss | -45.8317 |
| avg_hold_time_bars | 5.9757 |
| exposure | 0.2659 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
