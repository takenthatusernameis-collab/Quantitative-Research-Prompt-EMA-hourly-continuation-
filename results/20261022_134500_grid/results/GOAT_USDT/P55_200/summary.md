# EMA Hourly Continuation — GOAT/USDT P55_200

**Symbol:** GOAT/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 194 |
| net_profit_factor | 0.6370 |
| net_win_rate | 0.4742 |
| gross_profit_factor | 0.9193 |
| gross_win_rate | 0.4845 |
| sharpe_ratio | -2.4633 |
| sortino_ratio | -0.6545 |
| max_drawdown | 0.3875 |
| cagr | -0.2648 |
| net_avg_win | 66.0103 |
| net_avg_loss | -93.4700 |
| avg_hold_time_bars | 24.9948 |
| exposure | 0.4008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
