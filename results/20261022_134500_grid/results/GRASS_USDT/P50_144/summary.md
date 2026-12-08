# EMA Hourly Continuation — GRASS/USDT P50_144

**Symbol:** GRASS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 302 |
| net_profit_factor | 0.5644 |
| net_win_rate | 0.4437 |
| gross_profit_factor | 0.7952 |
| gross_win_rate | 0.4470 |
| sharpe_ratio | -3.9741 |
| sortino_ratio | -1.3170 |
| max_drawdown | 0.5725 |
| cagr | -0.4623 |
| net_avg_win | 55.3674 |
| net_avg_loss | -78.2423 |
| avg_hold_time_bars | 12.6159 |
| exposure | 0.3175 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
