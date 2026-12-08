# EMA Hourly Continuation — PORTAL/USDT P12_26

**Symbol:** PORTAL/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 780 |
| net_profit_factor | 0.3712 |
| net_win_rate | 0.4231 |
| gross_profit_factor | 0.6976 |
| gross_win_rate | 0.4346 |
| sharpe_ratio | -10.6241 |
| sortino_ratio | -5.6840 |
| max_drawdown | 0.9790 |
| cagr | -0.9388 |
| net_avg_win | 17.5000 |
| net_avg_loss | -34.5718 |
| avg_hold_time_bars | 3.4769 |
| exposure | 0.2260 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
