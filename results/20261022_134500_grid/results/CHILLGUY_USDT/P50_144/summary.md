# EMA Hourly Continuation — CHILLGUY/USDT P50_144

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 256 |
| net_profit_factor | 0.5354 |
| net_win_rate | 0.4180 |
| gross_profit_factor | 0.7285 |
| gross_win_rate | 0.4180 |
| sharpe_ratio | -4.4076 |
| sortino_ratio | -1.3410 |
| max_drawdown | 0.5943 |
| cagr | -0.4730 |
| net_avg_win | 62.9166 |
| net_avg_loss | -84.3861 |
| avg_hold_time_bars | 14.7461 |
| exposure | 0.3146 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
