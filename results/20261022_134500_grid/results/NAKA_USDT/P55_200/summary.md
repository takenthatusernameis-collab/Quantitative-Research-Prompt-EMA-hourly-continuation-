# EMA Hourly Continuation — NAKA/USDT P55_200

**Symbol:** NAKA/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 167 |
| net_profit_factor | 0.6697 |
| net_win_rate | 0.4790 |
| gross_profit_factor | 1.0377 |
| gross_win_rate | 0.5030 |
| sharpe_ratio | -2.3380 |
| sortino_ratio | -0.5772 |
| max_drawdown | 0.3749 |
| cagr | -0.2393 |
| net_avg_win | 79.1744 |
| net_avg_loss | -108.7182 |
| avg_hold_time_bars | 27.8743 |
| exposure | 0.3879 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
