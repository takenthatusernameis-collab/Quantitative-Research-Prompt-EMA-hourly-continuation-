# EMA Hourly Continuation — ALEPH/USDT P12_20

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.2509 |
| net_win_rate | 0.3633 |
| gross_profit_factor | 0.6624 |
| gross_win_rate | 0.4215 |
| sharpe_ratio | -12.4959 |
| sortino_ratio | -5.7634 |
| max_drawdown | 0.9854 |
| cagr | -0.9542 |
| net_avg_win | 16.0171 |
| net_avg_loss | -36.4346 |
| avg_hold_time_bars | 3.7390 |
| exposure | 0.1767 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
