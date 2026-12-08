# EMA Hourly Continuation — SUPRA/USDT P8_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 430 |
| net_profit_factor | 0.6180 |
| net_win_rate | 0.4256 |
| gross_profit_factor | 0.8118 |
| gross_win_rate | 0.4302 |
| sharpe_ratio | -4.7714 |
| sortino_ratio | -1.8881 |
| max_drawdown | 0.7064 |
| cagr | -0.5860 |
| net_avg_win | 61.9796 |
| net_avg_loss | -74.3078 |
| avg_hold_time_bars | 18.5419 |
| exposure | 0.6644 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
