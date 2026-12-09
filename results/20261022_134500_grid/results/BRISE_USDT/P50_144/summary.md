# EMA Hourly Continuation — BRISE/USDT P50_144

**Symbol:** BRISE/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.3457 |
| net_win_rate | 0.3161 |
| gross_profit_factor | 0.5120 |
| gross_win_rate | 0.3161 |
| sharpe_ratio | -9.0768 |
| sortino_ratio | -3.4367 |
| max_drawdown | 0.8917 |
| cagr | -0.8010 |
| net_avg_win | 38.5602 |
| net_avg_loss | -51.5498 |
| avg_hold_time_bars | 8.1269 |
| exposure | 0.2614 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
