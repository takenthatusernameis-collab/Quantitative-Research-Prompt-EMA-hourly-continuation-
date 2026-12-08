# EMA Hourly Continuation — C98/USDT P8_50

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 527 |
| net_profit_factor | 0.5644 |
| net_win_rate | 0.4668 |
| gross_profit_factor | 0.9015 |
| gross_win_rate | 0.4744 |
| sharpe_ratio | -5.4975 |
| sortino_ratio | -2.4129 |
| max_drawdown | 0.8061 |
| cagr | -0.6830 |
| net_avg_win | 41.7569 |
| net_avg_loss | -64.7653 |
| avg_hold_time_bars | 11.9431 |
| exposure | 0.5245 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
