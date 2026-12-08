# EMA Hourly Continuation — FORT/USDT P8_20

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 684 |
| net_profit_factor | 0.2774 |
| net_win_rate | 0.3655 |
| gross_profit_factor | 0.6263 |
| gross_win_rate | 0.3904 |
| sharpe_ratio | -11.8415 |
| sortino_ratio | -5.9395 |
| max_drawdown | 0.9816 |
| cagr | -0.9440 |
| net_avg_win | 15.0658 |
| net_avg_loss | -31.2895 |
| avg_hold_time_bars | 4.9211 |
| exposure | 0.2783 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
