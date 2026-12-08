# EMA Hourly Continuation — KAIA/USDT P26_200

**Symbol:** KAIA/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.5361 |
| net_win_rate | 0.4828 |
| gross_profit_factor | 0.9500 |
| gross_win_rate | 0.4914 |
| sharpe_ratio | -3.9121 |
| sortino_ratio | -1.1198 |
| max_drawdown | 0.5923 |
| cagr | -0.4294 |
| net_avg_win | 55.6336 |
| net_avg_loss | -96.8567 |
| avg_hold_time_bars | 30.8879 |
| exposure | 0.5923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
