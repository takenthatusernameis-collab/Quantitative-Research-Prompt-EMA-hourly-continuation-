# EMA Hourly Continuation — VERONA/USDT P34_55

**Symbol:** VERONA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.2689 |
| net_win_rate | 0.3686 |
| gross_profit_factor | 0.5850 |
| gross_win_rate | 0.4065 |
| sharpe_ratio | -9.0335 |
| sortino_ratio | -3.3645 |
| max_drawdown | 0.8995 |
| cagr | -0.8131 |
| net_avg_win | 24.3242 |
| net_avg_loss | -52.8017 |
| avg_hold_time_bars | 4.4797 |
| exposure | 0.1378 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
