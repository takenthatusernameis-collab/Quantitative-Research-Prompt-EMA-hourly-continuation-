# EMA Hourly Continuation — DRIFT/USDT P55_200

**Symbol:** DRIFT/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 143 |
| net_profit_factor | 0.6485 |
| net_win_rate | 0.4685 |
| gross_profit_factor | 0.8900 |
| gross_win_rate | 0.4685 |
| sharpe_ratio | -2.1817 |
| sortino_ratio | -0.4973 |
| max_drawdown | 0.3228 |
| cagr | -0.2112 |
| net_avg_win | 76.4017 |
| net_avg_loss | -103.8598 |
| avg_hold_time_bars | 41.8182 |
| exposure | 0.4983 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
