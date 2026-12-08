# EMA Hourly Continuation — PONKE/USDT P8_144

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.5793 |
| net_win_rate | 0.4328 |
| gross_profit_factor | 0.8464 |
| gross_win_rate | 0.4492 |
| sharpe_ratio | -4.2964 |
| sortino_ratio | -1.4126 |
| max_drawdown | 0.6137 |
| cagr | -0.4943 |
| net_avg_win | 63.6362 |
| net_avg_loss | -83.8130 |
| avg_hold_time_bars | 30.2656 |
| exposure | 0.7630 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
