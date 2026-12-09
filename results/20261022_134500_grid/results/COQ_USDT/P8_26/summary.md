# EMA Hourly Continuation — COQ/USDT P8_26

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 984 |
| net_profit_factor | 0.4361 |
| net_win_rate | 0.3598 |
| gross_profit_factor | 0.7256 |
| gross_win_rate | 0.3618 |
| sharpe_ratio | -13.8138 |
| sortino_ratio | -8.2605 |
| max_drawdown | 0.9964 |
| cagr | -0.9833 |
| net_avg_win | 21.7697 |
| net_avg_loss | -28.0472 |
| avg_hold_time_bars | 3.7520 |
| exposure | 0.3077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
