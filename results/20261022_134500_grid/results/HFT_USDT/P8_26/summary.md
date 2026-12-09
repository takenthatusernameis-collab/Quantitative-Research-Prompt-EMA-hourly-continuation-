# EMA Hourly Continuation — HFT/USDT P8_26

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 702 |
| net_profit_factor | 0.4014 |
| net_win_rate | 0.3989 |
| gross_profit_factor | 0.7286 |
| gross_win_rate | 0.4160 |
| sharpe_ratio | -10.1731 |
| sortino_ratio | -5.1174 |
| max_drawdown | 0.9707 |
| cagr | -0.9194 |
| net_avg_win | 23.2056 |
| net_avg_loss | -38.3618 |
| avg_hold_time_bars | 6.8234 |
| exposure | 0.3959 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
