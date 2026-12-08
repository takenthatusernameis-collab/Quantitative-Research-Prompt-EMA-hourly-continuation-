# EMA Hourly Continuation — NAKA/USDT P21_100

**Symbol:** NAKA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.5783 |
| net_win_rate | 0.4335 |
| gross_profit_factor | 0.8871 |
| gross_win_rate | 0.4494 |
| sharpe_ratio | -5.0270 |
| sortino_ratio | -1.6620 |
| max_drawdown | 0.7193 |
| cagr | -0.5742 |
| net_avg_win | 69.0009 |
| net_avg_loss | -91.3282 |
| avg_hold_time_bars | 17.8323 |
| exposure | 0.4696 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
