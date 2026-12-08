# EMA Hourly Continuation — POND/USDT P12_50

**Symbol:** POND/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 644 |
| net_profit_factor | 0.3760 |
| net_win_rate | 0.3509 |
| gross_profit_factor | 0.7113 |
| gross_win_rate | 0.3649 |
| sharpe_ratio | -11.0360 |
| sortino_ratio | -5.3270 |
| max_drawdown | 0.9730 |
| cagr | -0.9273 |
| net_avg_win | 25.9313 |
| net_avg_loss | -37.2837 |
| avg_hold_time_bars | 6.7578 |
| exposure | 0.3627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
