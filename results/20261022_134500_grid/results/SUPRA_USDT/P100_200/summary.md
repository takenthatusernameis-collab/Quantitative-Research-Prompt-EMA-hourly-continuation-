# EMA Hourly Continuation — SUPRA/USDT P100_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.5534 |
| net_win_rate | 0.4221 |
| gross_profit_factor | 0.7430 |
| gross_win_rate | 0.4221 |
| sharpe_ratio | -4.4383 |
| sortino_ratio | -1.4769 |
| max_drawdown | 0.6198 |
| cagr | -0.5043 |
| net_avg_win | 58.8798 |
| net_avg_loss | -77.6986 |
| avg_hold_time_bars | 6.4643 |
| exposure | 0.1659 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
