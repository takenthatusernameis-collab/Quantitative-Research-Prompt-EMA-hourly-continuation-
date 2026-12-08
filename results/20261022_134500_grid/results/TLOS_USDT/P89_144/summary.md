# EMA Hourly Continuation — TLOS/USDT P89_144

**Symbol:** TLOS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 149 |
| net_profit_factor | 0.3101 |
| net_win_rate | 0.4228 |
| gross_profit_factor | 0.7678 |
| gross_win_rate | 0.4497 |
| sharpe_ratio | -5.2002 |
| sortino_ratio | -1.2110 |
| max_drawdown | 0.6026 |
| cagr | -0.4790 |
| net_avg_win | 42.1341 |
| net_avg_loss | -99.5425 |
| avg_hold_time_bars | 10.1879 |
| exposure | 0.1265 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
