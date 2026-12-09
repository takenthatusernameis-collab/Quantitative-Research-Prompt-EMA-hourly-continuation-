# EMA Hourly Continuation — SWELL/USDT P8_144

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 431 |
| net_profit_factor | 0.5048 |
| net_win_rate | 0.4084 |
| gross_profit_factor | 0.7332 |
| gross_win_rate | 0.4130 |
| sharpe_ratio | -6.4175 |
| sortino_ratio | -2.5244 |
| max_drawdown | 0.8265 |
| cagr | -0.7040 |
| net_avg_win | 46.9918 |
| net_avg_loss | -64.2474 |
| avg_hold_time_bars | 17.3596 |
| exposure | 0.6235 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
