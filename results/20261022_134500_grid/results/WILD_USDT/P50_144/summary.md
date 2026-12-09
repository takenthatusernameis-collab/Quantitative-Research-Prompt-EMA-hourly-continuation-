# EMA Hourly Continuation — WILD/USDT P50_144

**Symbol:** WILD/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.7672 |
| net_win_rate | 0.4909 |
| gross_profit_factor | 1.0003 |
| gross_win_rate | 0.4982 |
| sharpe_ratio | -1.9237 |
| sortino_ratio | -0.6114 |
| max_drawdown | 0.3458 |
| cagr | -0.2493 |
| net_avg_win | 79.2911 |
| net_avg_loss | -99.6645 |
| avg_hold_time_bars | 13.8109 |
| exposure | 0.3165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
