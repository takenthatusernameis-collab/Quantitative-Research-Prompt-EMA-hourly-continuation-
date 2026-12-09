# EMA Hourly Continuation — PRCL/USDT P26_100

**Symbol:** PRCL/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.5224 |
| net_win_rate | 0.4154 |
| gross_profit_factor | 0.7566 |
| gross_win_rate | 0.4218 |
| sharpe_ratio | -6.7610 |
| sortino_ratio | -2.7686 |
| max_drawdown | 0.8484 |
| cagr | -0.7367 |
| net_avg_win | 47.4479 |
| net_avg_loss | -64.5468 |
| avg_hold_time_bars | 8.3448 |
| exposure | 0.3221 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
