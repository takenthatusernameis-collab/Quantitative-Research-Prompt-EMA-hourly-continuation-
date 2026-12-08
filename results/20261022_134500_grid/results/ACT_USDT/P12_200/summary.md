# EMA Hourly Continuation — ACT/USDT P12_200

**Symbol:** ACT/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.6357 |
| net_win_rate | 0.4515 |
| gross_profit_factor | 0.8299 |
| gross_win_rate | 0.4563 |
| sharpe_ratio | -2.6685 |
| sortino_ratio | -0.7283 |
| max_drawdown | 0.3839 |
| cagr | -0.2885 |
| net_avg_win | 69.9275 |
| net_avg_loss | -90.5296 |
| avg_hold_time_bars | 43.0583 |
| exposure | 0.7392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
