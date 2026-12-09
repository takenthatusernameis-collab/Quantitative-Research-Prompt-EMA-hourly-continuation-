# EMA Hourly Continuation — WILD/USDT P8_34

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 662 |
| net_profit_factor | 0.5746 |
| net_win_rate | 0.4350 |
| gross_profit_factor | 0.9222 |
| gross_win_rate | 0.4441 |
| sharpe_ratio | -7.1365 |
| sortino_ratio | -3.4877 |
| max_drawdown | 0.9105 |
| cagr | -0.8113 |
| net_avg_win | 42.1254 |
| net_avg_loss | -56.4528 |
| avg_hold_time_bars | 7.1027 |
| exposure | 0.3918 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
