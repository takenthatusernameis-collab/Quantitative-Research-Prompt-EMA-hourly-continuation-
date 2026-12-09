# EMA Hourly Continuation — MAPO/USDT P8_144

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 323 |
| net_profit_factor | 0.3958 |
| net_win_rate | 0.3870 |
| gross_profit_factor | 0.7426 |
| gross_win_rate | 0.4087 |
| sharpe_ratio | -7.3029 |
| sortino_ratio | -2.4792 |
| max_drawdown | 0.8433 |
| cagr | -0.7229 |
| net_avg_win | 43.3770 |
| net_avg_loss | -69.1828 |
| avg_hold_time_bars | 24.9133 |
| exposure | 0.6706 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
