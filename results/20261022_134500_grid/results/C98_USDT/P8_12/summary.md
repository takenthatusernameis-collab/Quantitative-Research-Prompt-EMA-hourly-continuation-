# EMA Hourly Continuation — C98/USDT P8_12

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 921 |
| net_profit_factor | 0.3369 |
| net_win_rate | 0.3692 |
| gross_profit_factor | 0.8520 |
| gross_win_rate | 0.4202 |
| sharpe_ratio | -15.9101 |
| sortino_ratio | -9.3312 |
| max_drawdown | 0.9989 |
| cagr | -0.9929 |
| net_avg_win | 14.9237 |
| net_avg_loss | -25.9253 |
| avg_hold_time_bars | 2.8035 |
| exposure | 0.2152 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
