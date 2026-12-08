# EMA Hourly Continuation — DMTR/USDT P34_55

**Symbol:** DMTR/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.4269 |
| net_win_rate | 0.4586 |
| gross_profit_factor | 0.8907 |
| gross_win_rate | 0.4751 |
| sharpe_ratio | -6.3155 |
| sortino_ratio | -2.3087 |
| max_drawdown | 0.7959 |
| cagr | -0.6810 |
| net_avg_win | 35.4939 |
| net_avg_loss | -70.4159 |
| avg_hold_time_bars | 3.7901 |
| exposure | 0.1143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
