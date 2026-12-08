# EMA Hourly Continuation — SUPRA/USDT P34_50

**Symbol:** SUPRA/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 569 |
| net_profit_factor | 0.3638 |
| net_win_rate | 0.3462 |
| gross_profit_factor | 0.6581 |
| gross_win_rate | 0.3533 |
| sharpe_ratio | -11.5711 |
| sortino_ratio | -5.2926 |
| max_drawdown | 0.9754 |
| cagr | -0.9322 |
| net_avg_win | 28.2940 |
| net_avg_loss | -41.1921 |
| avg_hold_time_bars | 2.3515 |
| exposure | 0.1115 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
