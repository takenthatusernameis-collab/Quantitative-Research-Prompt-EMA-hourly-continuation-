# EMA Hourly Continuation — SUPRA/USDT P100_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 351 |
| net_profit_factor | 0.4619 |
| net_win_rate | 0.4046 |
| gross_profit_factor | 0.7226 |
| gross_win_rate | 0.4046 |
| sharpe_ratio | -6.3808 |
| sortino_ratio | -2.2853 |
| max_drawdown | 0.7905 |
| cagr | -0.6656 |
| net_avg_win | 46.9617 |
| net_avg_loss | -69.0821 |
| avg_hold_time_bars | 3.6496 |
| exposure | 0.1067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
