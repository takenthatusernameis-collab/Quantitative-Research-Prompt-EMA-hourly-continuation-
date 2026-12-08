# EMA Hourly Continuation — DMTR/USDT P34_200

**Symbol:** DMTR/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 226 |
| net_profit_factor | 0.7870 |
| net_win_rate | 0.5088 |
| gross_profit_factor | 1.0298 |
| gross_win_rate | 0.5133 |
| sharpe_ratio | -1.4045 |
| sortino_ratio | -0.4074 |
| max_drawdown | 0.3023 |
| cagr | -0.1744 |
| net_avg_win | 74.1813 |
| net_avg_loss | -97.6553 |
| avg_hold_time_bars | 19.4027 |
| exposure | 0.3654 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
