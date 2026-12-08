# EMA Hourly Continuation — CHILLGUY/USDT P20_26

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 644 |
| net_profit_factor | 0.3314 |
| net_win_rate | 0.4099 |
| gross_profit_factor | 0.7431 |
| gross_win_rate | 0.4394 |
| sharpe_ratio | -11.1983 |
| sortino_ratio | -5.4813 |
| max_drawdown | 0.9780 |
| cagr | -0.9374 |
| net_avg_win | 18.3575 |
| net_avg_loss | -38.4787 |
| avg_hold_time_bars | 2.3416 |
| exposure | 0.1257 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
