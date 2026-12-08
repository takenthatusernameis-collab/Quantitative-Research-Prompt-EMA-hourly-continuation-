# EMA Hourly Continuation — TOSHI/USDT P26_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.5616 |
| net_win_rate | 0.4542 |
| gross_profit_factor | 0.8296 |
| gross_win_rate | 0.4618 |
| sharpe_ratio | -3.7125 |
| sortino_ratio | -1.1285 |
| max_drawdown | 0.5557 |
| cagr | -0.4241 |
| net_avg_win | 57.4027 |
| net_avg_loss | -85.0655 |
| avg_hold_time_bars | 24.4885 |
| exposure | 0.5303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
