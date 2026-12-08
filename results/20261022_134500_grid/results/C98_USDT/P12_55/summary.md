# EMA Hourly Continuation — C98/USDT P12_55

**Symbol:** C98/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.5362 |
| net_win_rate | 0.4517 |
| gross_profit_factor | 0.8917 |
| gross_win_rate | 0.4682 |
| sharpe_ratio | -5.9040 |
| sortino_ratio | -2.5004 |
| max_drawdown | 0.8148 |
| cagr | -0.6934 |
| net_avg_win | 42.1479 |
| net_avg_loss | -64.7658 |
| avg_hold_time_bars | 10.8747 |
| exposure | 0.4413 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
