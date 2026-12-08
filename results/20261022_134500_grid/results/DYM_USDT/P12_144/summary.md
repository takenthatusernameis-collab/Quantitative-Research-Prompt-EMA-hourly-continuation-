# EMA Hourly Continuation — DYM/USDT P12_144

**Symbol:** DYM/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.6548 |
| net_win_rate | 0.4794 |
| gross_profit_factor | 0.9111 |
| gross_win_rate | 0.4831 |
| sharpe_ratio | -2.7954 |
| sortino_ratio | -0.8727 |
| max_drawdown | 0.4737 |
| cagr | -0.3381 |
| net_avg_win | 63.9837 |
| net_avg_loss | -89.9836 |
| avg_hold_time_bars | 30.6592 |
| exposure | 0.6822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
