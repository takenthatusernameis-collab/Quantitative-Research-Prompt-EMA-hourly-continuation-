# EMA Hourly Continuation — GAS/USDT P21_144

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.5487 |
| net_win_rate | 0.4595 |
| gross_profit_factor | 0.9247 |
| gross_win_rate | 0.4749 |
| sharpe_ratio | -4.2034 |
| sortino_ratio | -1.2764 |
| max_drawdown | 0.5944 |
| cagr | -0.4686 |
| net_avg_win | 59.1916 |
| net_avg_loss | -91.6954 |
| avg_hold_time_bars | 25.3050 |
| exposure | 0.5462 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
