# EMA Hourly Continuation — ALICE/USDT P12_144

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.6084 |
| net_win_rate | 0.4768 |
| gross_profit_factor | 0.8980 |
| gross_win_rate | 0.4823 |
| sharpe_ratio | -3.8267 |
| sortino_ratio | -1.3825 |
| max_drawdown | 0.6161 |
| cagr | -0.4886 |
| net_avg_win | 53.3456 |
| net_avg_loss | -79.9201 |
| avg_hold_time_bars | 18.9428 |
| exposure | 0.5793 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
