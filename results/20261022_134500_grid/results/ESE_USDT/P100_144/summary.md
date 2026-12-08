# EMA Hourly Continuation — ESE/USDT P100_144

**Symbol:** ESE/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.4462 |
| net_win_rate | 0.4324 |
| gross_profit_factor | 0.7815 |
| gross_win_rate | 0.4435 |
| sharpe_ratio | -4.9811 |
| sortino_ratio | -1.4829 |
| max_drawdown | 0.8421 |
| cagr | -0.5189 |
| net_avg_win | 34.7421 |
| net_avg_loss | -59.3057 |
| avg_hold_time_bars | 7.1530 |
| exposure | 0.1466 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
