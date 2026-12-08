# EMA Hourly Continuation — GRASS/USDT P34_144

**Symbol:** GRASS/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.5311 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7250 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -4.3132 |
| sortino_ratio | -1.4355 |
| max_drawdown | 0.6071 |
| cagr | -0.4944 |
| net_avg_win | 52.0962 |
| net_avg_loss | -73.5685 |
| avg_hold_time_bars | 14.9870 |
| exposure | 0.3847 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
