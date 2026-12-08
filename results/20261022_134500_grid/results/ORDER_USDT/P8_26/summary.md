# EMA Hourly Continuation — ORDER/USDT P8_26

**Symbol:** ORDER/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 769 |
| net_profit_factor | 0.4897 |
| net_win_rate | 0.4304 |
| gross_profit_factor | 0.8740 |
| gross_win_rate | 0.4590 |
| sharpe_ratio | -9.2479 |
| sortino_ratio | -4.8936 |
| max_drawdown | 0.9632 |
| cagr | -0.9087 |
| net_avg_win | 27.8972 |
| net_avg_loss | -43.0527 |
| avg_hold_time_bars | 4.7568 |
| exposure | 0.3048 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
