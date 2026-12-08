# EMA Hourly Continuation — ALICE/USDT P89_100

**Symbol:** ALICE/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 378 |
| net_profit_factor | 0.2467 |
| net_win_rate | 0.3677 |
| gross_profit_factor | 0.7454 |
| gross_win_rate | 0.4153 |
| sharpe_ratio | -10.6266 |
| sortino_ratio | -4.0576 |
| max_drawdown | 0.9468 |
| cagr | -0.8817 |
| net_avg_win | 22.2947 |
| net_avg_loss | -52.5601 |
| avg_hold_time_bars | 2.6296 |
| exposure | 0.0828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
