# EMA Hourly Continuation — HFT/USDT P12_50

**Symbol:** HFT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 695 |
| net_profit_factor | 0.3840 |
| net_win_rate | 0.3770 |
| gross_profit_factor | 0.6186 |
| gross_win_rate | 0.3799 |
| sharpe_ratio | -10.1724 |
| sortino_ratio | -5.0503 |
| max_drawdown | 0.9691 |
| cagr | -0.9176 |
| net_avg_win | 23.0387 |
| net_avg_loss | -36.2998 |
| avg_hold_time_bars | 5.8906 |
| exposure | 0.3384 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
