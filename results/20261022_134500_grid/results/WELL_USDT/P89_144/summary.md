# EMA Hourly Continuation — WELL/USDT P89_144

**Symbol:** WELL/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.4121 |
| net_win_rate | 0.3778 |
| gross_profit_factor | 0.6864 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -5.6988 |
| sortino_ratio | -1.6423 |
| max_drawdown | 0.6756 |
| cagr | -0.5491 |
| net_avg_win | 54.7738 |
| net_avg_loss | -80.6943 |
| avg_hold_time_bars | 8.2267 |
| exposure | 0.1542 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
