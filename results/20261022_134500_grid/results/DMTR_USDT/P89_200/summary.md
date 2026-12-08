# EMA Hourly Continuation — DMTR/USDT P89_200

**Symbol:** DMTR/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.7741 |
| net_win_rate | 0.5291 |
| gross_profit_factor | 1.1197 |
| gross_win_rate | 0.5340 |
| sharpe_ratio | -1.4298 |
| sortino_ratio | -0.3982 |
| max_drawdown | 0.3051 |
| cagr | -0.1702 |
| net_avg_win | 70.8911 |
| net_avg_loss | -102.9094 |
| avg_hold_time_bars | 9.5049 |
| exposure | 0.1632 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
