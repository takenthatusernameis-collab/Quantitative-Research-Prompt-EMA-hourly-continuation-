# EMA Hourly Continuation — GAS/USDT P21_200

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.6576 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0485 |
| gross_win_rate | 0.5097 |
| sharpe_ratio | -2.5673 |
| sortino_ratio | -0.7004 |
| max_drawdown | 0.3856 |
| cagr | -0.2850 |
| net_avg_win | 68.6908 |
| net_avg_loss | -104.4577 |
| avg_hold_time_bars | 37.2913 |
| exposure | 0.6402 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
