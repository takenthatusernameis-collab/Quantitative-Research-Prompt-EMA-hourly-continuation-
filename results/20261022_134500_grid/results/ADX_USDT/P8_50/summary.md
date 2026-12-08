# EMA Hourly Continuation — ADX/USDT P8_50

**Symbol:** ADX/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.4043 |
| net_win_rate | 0.4244 |
| gross_profit_factor | 0.8483 |
| gross_win_rate | 0.4593 |
| sharpe_ratio | -8.0463 |
| sortino_ratio | -3.5175 |
| max_drawdown | 0.9031 |
| cagr | -0.8156 |
| net_avg_win | 27.9355 |
| net_avg_loss | -50.9457 |
| avg_hold_time_bars | 9.3178 |
| exposure | 0.4007 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
