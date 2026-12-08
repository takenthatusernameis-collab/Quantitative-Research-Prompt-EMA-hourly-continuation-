# EMA Hourly Continuation — GIGA/USDT P8_12

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1004 |
| net_profit_factor | 0.3271 |
| net_win_rate | 0.3745 |
| gross_profit_factor | 0.7825 |
| gross_win_rate | 0.4074 |
| sharpe_ratio | -15.5107 |
| sortino_ratio | -9.4819 |
| max_drawdown | 0.9987 |
| cagr | -0.9917 |
| net_avg_win | 12.9128 |
| net_avg_loss | -23.6335 |
| avg_hold_time_bars | 2.1255 |
| exposure | 0.1764 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
