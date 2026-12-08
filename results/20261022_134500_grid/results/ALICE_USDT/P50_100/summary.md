# EMA Hourly Continuation — ALICE/USDT P50_100

**Symbol:** ALICE/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 370 |
| net_profit_factor | 0.5184 |
| net_win_rate | 0.4432 |
| gross_profit_factor | 0.8834 |
| gross_win_rate | 0.4595 |
| sharpe_ratio | -5.6387 |
| sortino_ratio | -2.0757 |
| max_drawdown | 0.7460 |
| cagr | -0.6299 |
| net_avg_win | 48.8103 |
| net_avg_loss | -74.9615 |
| avg_hold_time_bars | 6.0054 |
| exposure | 0.1852 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
