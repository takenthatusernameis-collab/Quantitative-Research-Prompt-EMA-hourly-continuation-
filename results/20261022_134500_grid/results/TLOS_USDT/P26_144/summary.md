# EMA Hourly Continuation — TLOS/USDT P26_144

**Symbol:** TLOS/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 192 |
| net_profit_factor | 0.6159 |
| net_win_rate | 0.4948 |
| gross_profit_factor | 1.0392 |
| gross_win_rate | 0.5052 |
| sharpe_ratio | -3.0009 |
| sortino_ratio | -0.7754 |
| max_drawdown | 0.4770 |
| cagr | -0.3271 |
| net_avg_win | 70.6930 |
| net_avg_loss | -112.4134 |
| avg_hold_time_bars | 30.5990 |
| exposure | 0.4896 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
