# EMA Hourly Continuation — ZEUS/USDT P8_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.4792 |
| net_win_rate | 0.3729 |
| gross_profit_factor | 0.6601 |
| gross_win_rate | 0.3797 |
| sharpe_ratio | -5.7181 |
| sortino_ratio | -1.8539 |
| max_drawdown | 0.7058 |
| cagr | -0.5870 |
| net_avg_win | 58.7343 |
| net_avg_loss | -72.8805 |
| avg_hold_time_bars | 32.4847 |
| exposure | 0.7986 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
