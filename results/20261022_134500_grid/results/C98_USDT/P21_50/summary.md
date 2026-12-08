# EMA Hourly Continuation — C98/USDT P21_50

**Symbol:** C98/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.4586 |
| net_win_rate | 0.4340 |
| gross_profit_factor | 0.8501 |
| gross_win_rate | 0.4627 |
| sharpe_ratio | -7.5200 |
| sortino_ratio | -3.3001 |
| max_drawdown | 0.8986 |
| cagr | -0.7984 |
| net_avg_win | 33.1526 |
| net_avg_loss | -55.4421 |
| avg_hold_time_bars | 5.6176 |
| exposure | 0.2448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
