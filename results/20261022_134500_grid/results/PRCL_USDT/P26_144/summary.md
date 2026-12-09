# EMA Hourly Continuation — PRCL/USDT P26_144

**Symbol:** PRCL/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.5304 |
| net_win_rate | 0.4045 |
| gross_profit_factor | 0.7387 |
| gross_win_rate | 0.4119 |
| sharpe_ratio | -6.2049 |
| sortino_ratio | -2.3435 |
| max_drawdown | 0.8076 |
| cagr | -0.6798 |
| net_avg_win | 54.9106 |
| net_avg_loss | -70.3164 |
| avg_hold_time_bars | 12.1067 |
| exposure | 0.4033 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
