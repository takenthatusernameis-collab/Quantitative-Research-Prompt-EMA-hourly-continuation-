# EMA Hourly Continuation — SUPRA/USDT P12_20

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 933 |
| net_profit_factor | 0.4327 |
| net_win_rate | 0.3505 |
| gross_profit_factor | 0.8625 |
| gross_win_rate | 0.3687 |
| sharpe_ratio | -15.2197 |
| sortino_ratio | -8.9630 |
| max_drawdown | 0.9981 |
| cagr | -0.9895 |
| net_avg_win | 23.2806 |
| net_avg_loss | -29.0317 |
| avg_hold_time_bars | 2.0825 |
| exposure | 0.1619 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
