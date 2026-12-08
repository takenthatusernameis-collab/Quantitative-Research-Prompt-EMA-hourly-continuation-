# EMA Hourly Continuation — CHILLGUY/USDT P26_55

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 506 |
| net_profit_factor | 0.4621 |
| net_win_rate | 0.4269 |
| gross_profit_factor | 0.7579 |
| gross_win_rate | 0.4407 |
| sharpe_ratio | -7.1571 |
| sortino_ratio | -3.0573 |
| max_drawdown | 0.8750 |
| cagr | -0.7759 |
| net_avg_win | 34.6429 |
| net_avg_loss | -55.8402 |
| avg_hold_time_bars | 4.4051 |
| exposure | 0.1857 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
