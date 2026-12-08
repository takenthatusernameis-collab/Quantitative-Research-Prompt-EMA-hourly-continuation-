# EMA Hourly Continuation — POND/USDT P8_55

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 667 |
| net_profit_factor | 0.4071 |
| net_win_rate | 0.3553 |
| gross_profit_factor | 0.7059 |
| gross_win_rate | 0.3703 |
| sharpe_ratio | -10.4591 |
| sortino_ratio | -5.1230 |
| max_drawdown | 0.9687 |
| cagr | -0.9172 |
| net_avg_win | 28.0169 |
| net_avg_loss | -37.9309 |
| avg_hold_time_bars | 8.6987 |
| exposure | 0.4835 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
