# EMA Hourly Continuation — COOKIE/USDT P20_21

**Symbol:** COOKIE/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 625 |
| net_profit_factor | 0.1530 |
| net_win_rate | 0.3072 |
| gross_profit_factor | 0.5460 |
| gross_win_rate | 0.4096 |
| sharpe_ratio | -16.1217 |
| sortino_ratio | -8.1111 |
| max_drawdown | 0.9977 |
| cagr | -0.9880 |
| net_avg_win | 9.3868 |
| net_avg_loss | -27.2028 |
| avg_hold_time_bars | 1.9872 |
| exposure | 0.1035 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
