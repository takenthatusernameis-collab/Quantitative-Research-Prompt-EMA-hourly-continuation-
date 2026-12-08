# EMA Hourly Continuation — SPX/USDT P8_20

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 948 |
| net_profit_factor | 0.4648 |
| net_win_rate | 0.4251 |
| gross_profit_factor | 0.8159 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -11.2161 |
| sortino_ratio | -6.5308 |
| max_drawdown | 0.9892 |
| cagr | -0.9623 |
| net_avg_win | 21.3175 |
| net_avg_loss | -33.9135 |
| avg_hold_time_bars | 2.7679 |
| exposure | 0.2169 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
