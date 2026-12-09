# EMA Hourly Continuation — SWELL/USDT P12_50

**Symbol:** SWELL/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 601 |
| net_profit_factor | 0.4846 |
| net_win_rate | 0.3960 |
| gross_profit_factor | 0.7947 |
| gross_win_rate | 0.4110 |
| sharpe_ratio | -8.6433 |
| sortino_ratio | -4.0247 |
| max_drawdown | 0.9367 |
| cagr | -0.8593 |
| net_avg_win | 36.8207 |
| net_avg_loss | -49.8132 |
| avg_hold_time_bars | 6.9601 |
| exposure | 0.3486 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
