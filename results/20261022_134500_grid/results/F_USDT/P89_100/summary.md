# EMA Hourly Continuation — F/USDT P89_100

**Symbol:** F/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.2744 |
| net_win_rate | 0.3639 |
| gross_profit_factor | 0.7096 |
| gross_win_rate | 0.4159 |
| sharpe_ratio | -9.7090 |
| sortino_ratio | -3.4548 |
| max_drawdown | 0.9149 |
| cagr | -0.8336 |
| net_avg_win | 29.0608 |
| net_avg_loss | -60.5819 |
| avg_hold_time_bars | 2.8073 |
| exposure | 0.0765 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
