# EMA Hourly Continuation — XAVA/USDT P21_144

**Symbol:** XAVA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.4376 |
| net_win_rate | 0.4364 |
| gross_profit_factor | 0.7677 |
| gross_win_rate | 0.4500 |
| sharpe_ratio | -4.5905 |
| sortino_ratio | -1.2977 |
| max_drawdown | 0.6353 |
| cagr | -0.4729 |
| net_avg_win | 47.3420 |
| net_avg_loss | -83.7532 |
| avg_hold_time_bars | 31.7727 |
| exposure | 0.5825 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
