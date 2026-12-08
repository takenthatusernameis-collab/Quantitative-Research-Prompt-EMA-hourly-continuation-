# EMA Hourly Continuation — TLOS/USDT P8_200

**Symbol:** TLOS/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 134 |
| net_profit_factor | 0.8989 |
| net_win_rate | 0.5522 |
| gross_profit_factor | 1.3015 |
| gross_win_rate | 0.5672 |
| sharpe_ratio | -0.4250 |
| sortino_ratio | -0.0927 |
| max_drawdown | 0.2304 |
| cagr | -0.0487 |
| net_avg_win | 79.3991 |
| net_avg_loss | -108.9406 |
| avg_hold_time_bars | 72.9776 |
| exposure | 0.8149 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
