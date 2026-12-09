# EMA Hourly Continuation — LMWR/USDT P8_144

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.5359 |
| net_win_rate | 0.4458 |
| gross_profit_factor | 0.8351 |
| gross_win_rate | 0.4559 |
| sharpe_ratio | -5.2437 |
| sortino_ratio | -1.9760 |
| max_drawdown | 0.7520 |
| cagr | -0.6149 |
| net_avg_win | 47.5924 |
| net_avg_loss | -71.4463 |
| avg_hold_time_bars | 20.6725 |
| exposure | 0.6839 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
