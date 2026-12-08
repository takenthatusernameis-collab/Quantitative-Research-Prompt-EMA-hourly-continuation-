# EMA Hourly Continuation — ALICE/USDT P8_20

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 882 |
| net_profit_factor | 0.4513 |
| net_win_rate | 0.4331 |
| gross_profit_factor | 0.8778 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -10.8446 |
| sortino_ratio | -6.1896 |
| max_drawdown | 0.9848 |
| cagr | -0.9516 |
| net_avg_win | 21.1941 |
| net_avg_loss | -35.8765 |
| avg_hold_time_bars | 3.3730 |
| exposure | 0.2479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
