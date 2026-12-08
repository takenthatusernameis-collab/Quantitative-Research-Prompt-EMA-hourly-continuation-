# EMA Hourly Continuation — NATIX/USDT P26_55

**Symbol:** NATIX/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.2808 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.6497 |
| gross_win_rate | 0.3541 |
| sharpe_ratio | -10.2700 |
| sortino_ratio | -4.1623 |
| max_drawdown | 0.9457 |
| cagr | -0.8786 |
| net_avg_win | 24.2511 |
| net_avg_loss | -44.2073 |
| avg_hold_time_bars | 5.3653 |
| exposure | 0.2008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
