# EMA Hourly Continuation — CVC/USDT P8_55

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.6087 |
| net_win_rate | 0.4932 |
| gross_profit_factor | 1.0002 |
| gross_win_rate | 0.5068 |
| sharpe_ratio | -3.6590 |
| sortino_ratio | -1.3421 |
| max_drawdown | 0.6054 |
| cagr | -0.4669 |
| net_avg_win | 49.9021 |
| net_avg_loss | -79.7698 |
| avg_hold_time_bars | 17.1781 |
| exposure | 0.5225 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
