# EMA Hourly Continuation — XAVA/USDT P34_200

**Symbol:** XAVA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 149 |
| net_profit_factor | 0.5928 |
| net_win_rate | 0.4899 |
| gross_profit_factor | 0.9441 |
| gross_win_rate | 0.4966 |
| sharpe_ratio | -2.4308 |
| sortino_ratio | -0.5569 |
| max_drawdown | 0.4075 |
| cagr | -0.2433 |
| net_avg_win | 63.3052 |
| net_avg_loss | -102.5671 |
| avg_hold_time_bars | 40.4161 |
| exposure | 0.5018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
