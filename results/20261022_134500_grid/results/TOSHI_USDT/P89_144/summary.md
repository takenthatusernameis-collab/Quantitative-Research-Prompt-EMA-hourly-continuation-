# EMA Hourly Continuation — TOSHI/USDT P89_144

**Symbol:** TOSHI/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.5060 |
| net_win_rate | 0.4399 |
| gross_profit_factor | 0.9310 |
| gross_win_rate | 0.4742 |
| sharpe_ratio | -5.1647 |
| sortino_ratio | -1.6756 |
| max_drawdown | 0.6814 |
| cagr | -0.5561 |
| net_avg_win | 53.9553 |
| net_avg_loss | -83.7335 |
| avg_hold_time_bars | 5.2680 |
| exposure | 0.1267 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
