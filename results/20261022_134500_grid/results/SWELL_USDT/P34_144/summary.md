# EMA Hourly Continuation — SWELL/USDT P34_144

**Symbol:** SWELL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.5415 |
| net_win_rate | 0.4171 |
| gross_profit_factor | 0.8062 |
| gross_win_rate | 0.4309 |
| sharpe_ratio | -5.4491 |
| sortino_ratio | -1.9681 |
| max_drawdown | 0.7511 |
| cagr | -0.6109 |
| net_avg_win | 56.7578 |
| net_avg_loss | -75.0039 |
| avg_hold_time_bars | 12.3370 |
| exposure | 0.3722 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
