# EMA Hourly Continuation — VERONA/USDT P34_144

**Symbol:** VERONA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 255 |
| net_profit_factor | 0.4142 |
| net_win_rate | 0.3765 |
| gross_profit_factor | 0.6099 |
| gross_win_rate | 0.3804 |
| sharpe_ratio | -5.5590 |
| sortino_ratio | -1.6772 |
| max_drawdown | 0.6762 |
| cagr | -0.5579 |
| net_avg_win | 49.5840 |
| net_avg_loss | -72.2699 |
| avg_hold_time_bars | 15.2980 |
| exposure | 0.3251 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
