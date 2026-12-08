# EMA Hourly Continuation — SUPRA/USDT P50_55

**Symbol:** SUPRA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 493 |
| net_profit_factor | 0.2359 |
| net_win_rate | 0.2860 |
| gross_profit_factor | 0.5648 |
| gross_win_rate | 0.3103 |
| sharpe_ratio | -13.8930 |
| sortino_ratio | -6.0952 |
| max_drawdown | 0.9891 |
| cagr | -0.9630 |
| net_avg_win | 21.6520 |
| net_avg_loss | -36.7717 |
| avg_hold_time_bars | 2.0325 |
| exposure | 0.0835 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
