# EMA Hourly Continuation — DRIFT/USDT P8_144

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 0.8697 |
| net_win_rate | 0.5311 |
| gross_profit_factor | 1.1896 |
| gross_win_rate | 0.5424 |
| sharpe_ratio | -0.7325 |
| sortino_ratio | -0.1886 |
| max_drawdown | 0.2335 |
| cagr | -0.0877 |
| net_avg_win | 83.8620 |
| net_avg_loss | -109.2038 |
| avg_hold_time_bars | 55.1864 |
| exposure | 0.8140 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
