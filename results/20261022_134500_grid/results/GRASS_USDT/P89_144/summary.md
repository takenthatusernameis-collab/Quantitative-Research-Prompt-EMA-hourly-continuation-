# EMA Hourly Continuation — GRASS/USDT P89_144

**Symbol:** GRASS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.5179 |
| net_win_rate | 0.4441 |
| gross_profit_factor | 0.8203 |
| gross_win_rate | 0.4542 |
| sharpe_ratio | -4.5261 |
| sortino_ratio | -1.5006 |
| max_drawdown | 0.6158 |
| cagr | -0.5026 |
| net_avg_win | 50.4971 |
| net_avg_loss | -77.8865 |
| avg_hold_time_bars | 4.7559 |
| exposure | 0.1169 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
