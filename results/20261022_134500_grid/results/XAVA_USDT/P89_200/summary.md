# EMA Hourly Continuation — XAVA/USDT P89_200

**Symbol:** XAVA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 139 |
| net_profit_factor | 0.5689 |
| net_win_rate | 0.5108 |
| gross_profit_factor | 1.0701 |
| gross_win_rate | 0.5252 |
| sharpe_ratio | -2.4736 |
| sortino_ratio | -0.5570 |
| max_drawdown | 0.3641 |
| cagr | -0.2390 |
| net_avg_win | 57.9991 |
| net_avg_loss | -106.4490 |
| avg_hold_time_bars | 22.4029 |
| exposure | 0.2595 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
