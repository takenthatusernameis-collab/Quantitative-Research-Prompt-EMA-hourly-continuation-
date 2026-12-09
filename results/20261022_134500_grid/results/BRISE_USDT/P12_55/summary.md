# EMA Hourly Continuation — BRISE/USDT P12_55

**Symbol:** BRISE/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 772 |
| net_profit_factor | 0.3584 |
| net_win_rate | 0.3394 |
| gross_profit_factor | 0.5656 |
| gross_win_rate | 0.3394 |
| sharpe_ratio | -12.2323 |
| sortino_ratio | -6.5516 |
| max_drawdown | 0.9859 |
| cagr | -0.9545 |
| net_avg_win | 21.0071 |
| net_avg_loss | -30.1149 |
| avg_hold_time_bars | 5.5920 |
| exposure | 0.3598 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
