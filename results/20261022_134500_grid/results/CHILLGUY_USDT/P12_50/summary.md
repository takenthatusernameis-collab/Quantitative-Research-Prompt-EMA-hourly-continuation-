# EMA Hourly Continuation — CHILLGUY/USDT P12_50

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 599 |
| net_profit_factor | 0.5303 |
| net_win_rate | 0.4491 |
| gross_profit_factor | 0.8264 |
| gross_win_rate | 0.4624 |
| sharpe_ratio | -6.3601 |
| sortino_ratio | -2.9615 |
| max_drawdown | 0.8657 |
| cagr | -0.7582 |
| net_avg_win | 35.9655 |
| net_avg_loss | -55.2851 |
| avg_hold_time_bars | 7.0000 |
| exposure | 0.3494 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
