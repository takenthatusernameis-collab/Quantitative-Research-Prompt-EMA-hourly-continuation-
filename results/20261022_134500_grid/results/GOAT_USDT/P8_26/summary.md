# EMA Hourly Continuation — GOAT/USDT P8_26

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 832 |
| net_profit_factor | 0.4185 |
| net_win_rate | 0.4327 |
| gross_profit_factor | 0.7829 |
| gross_win_rate | 0.4435 |
| sharpe_ratio | -10.6568 |
| sortino_ratio | -5.8105 |
| max_drawdown | 0.9834 |
| cagr | -0.9469 |
| net_avg_win | 19.6443 |
| net_avg_loss | -35.8021 |
| avg_hold_time_bars | 4.1983 |
| exposure | 0.2887 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
