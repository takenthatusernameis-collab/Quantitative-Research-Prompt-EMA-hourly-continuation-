# EMA Hourly Continuation — MAVIA/USDT P20_21

**Symbol:** MAVIA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 782 |
| net_profit_factor | 0.1647 |
| net_win_rate | 0.3082 |
| gross_profit_factor | 0.5798 |
| gross_win_rate | 0.3913 |
| sharpe_ratio | -18.4802 |
| sortino_ratio | -10.3856 |
| max_drawdown | 0.9997 |
| cagr | -0.9971 |
| net_avg_win | 8.1789 |
| net_avg_loss | -22.1215 |
| avg_hold_time_bars | 1.9680 |
| exposure | 0.1283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
