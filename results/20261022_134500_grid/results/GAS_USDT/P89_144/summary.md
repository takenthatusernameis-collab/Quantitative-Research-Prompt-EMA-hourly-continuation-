# EMA Hourly Continuation — GAS/USDT P89_144

**Symbol:** GAS/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 290 |
| net_profit_factor | 0.3524 |
| net_win_rate | 0.4103 |
| gross_profit_factor | 0.7718 |
| gross_win_rate | 0.4345 |
| sharpe_ratio | -7.4058 |
| sortino_ratio | -2.4511 |
| max_drawdown | 0.8146 |
| cagr | -0.7067 |
| net_avg_win | 37.2052 |
| net_avg_loss | -73.4727 |
| avg_hold_time_bars | 6.4759 |
| exposure | 0.1565 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
