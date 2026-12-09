# EMA Hourly Continuation — KRL/USDT P8_144

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 154 |
| net_profit_factor | 0.4759 |
| net_win_rate | 0.5065 |
| gross_profit_factor | 1.0819 |
| gross_win_rate | 0.5260 |
| sharpe_ratio | -3.4024 |
| sortino_ratio | -0.7829 |
| max_drawdown | 0.4702 |
| cagr | -0.3388 |
| net_avg_win | 50.3617 |
| net_avg_loss | -108.6095 |
| avg_hold_time_bars | 58.6948 |
| exposure | 0.7532 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
