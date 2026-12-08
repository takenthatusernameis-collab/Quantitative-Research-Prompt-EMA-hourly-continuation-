# EMA Hourly Continuation — CHILLGUY/USDT P26_50

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 521 |
| net_profit_factor | 0.4442 |
| net_win_rate | 0.4223 |
| gross_profit_factor | 0.7492 |
| gross_win_rate | 0.4357 |
| sharpe_ratio | -7.7679 |
| sortino_ratio | -3.3831 |
| max_drawdown | 0.8981 |
| cagr | -0.8072 |
| net_avg_win | 32.5176 |
| net_avg_loss | -53.5056 |
| avg_hold_time_bars | 4.0154 |
| exposure | 0.1743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
