# EMA Hourly Continuation — TOSHI/USDT P26_34

**Symbol:** TOSHI/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.2929 |
| net_win_rate | 0.3787 |
| gross_profit_factor | 0.6685 |
| gross_win_rate | 0.4131 |
| sharpe_ratio | -12.7531 |
| sortino_ratio | -6.0743 |
| max_drawdown | 0.9887 |
| cagr | -0.9607 |
| net_avg_win | 17.7248 |
| net_avg_loss | -36.8864 |
| avg_hold_time_bars | 2.4148 |
| exposure | 0.1217 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
