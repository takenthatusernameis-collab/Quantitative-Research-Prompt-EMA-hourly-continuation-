# EMA Hourly Continuation — SUPRA/USDT P89_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.2531 |
| net_win_rate | 0.3037 |
| gross_profit_factor | 0.5359 |
| gross_win_rate | 0.3194 |
| sharpe_ratio | -11.1927 |
| sortino_ratio | -4.2815 |
| max_drawdown | 0.9506 |
| cagr | -0.8887 |
| net_avg_win | 27.7740 |
| net_avg_loss | -47.8480 |
| avg_hold_time_bars | 2.2932 |
| exposure | 0.0730 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
