# EMA Hourly Continuation — ORAI/USDT P100_200

**Symbol:** ORAI/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 213 |
| net_profit_factor | 0.6224 |
| net_win_rate | 0.4460 |
| gross_profit_factor | 0.8282 |
| gross_win_rate | 0.4507 |
| sharpe_ratio | -2.9316 |
| sortino_ratio | -0.8139 |
| max_drawdown | 0.4402 |
| cagr | -0.3208 |
| net_avg_win | 71.3827 |
| net_avg_loss | -92.3297 |
| avg_hold_time_bars | 11.9202 |
| exposure | 0.2116 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
