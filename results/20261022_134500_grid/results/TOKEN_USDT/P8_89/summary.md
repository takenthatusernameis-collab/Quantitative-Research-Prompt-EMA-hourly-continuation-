# EMA Hourly Continuation — TOKEN/USDT P8_89

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.5905 |
| net_win_rate | 0.4821 |
| gross_profit_factor | 0.9324 |
| gross_win_rate | 0.4869 |
| sharpe_ratio | -4.2811 |
| sortino_ratio | -1.6707 |
| max_drawdown | 0.6729 |
| cagr | -0.5504 |
| net_avg_win | 47.4950 |
| net_avg_loss | -74.8776 |
| avg_hold_time_bars | 18.1575 |
| exposure | 0.6340 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
