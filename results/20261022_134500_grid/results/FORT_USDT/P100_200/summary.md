# EMA Hourly Continuation — FORT/USDT P100_200

**Symbol:** FORT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.3873 |
| net_win_rate | 0.3724 |
| gross_profit_factor | 0.6190 |
| gross_win_rate | 0.3766 |
| sharpe_ratio | -5.9342 |
| sortino_ratio | -1.7525 |
| max_drawdown | 0.6798 |
| cagr | -0.5617 |
| net_avg_win | 48.2753 |
| net_avg_loss | -73.9652 |
| avg_hold_time_bars | 10.6778 |
| exposure | 0.2110 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
