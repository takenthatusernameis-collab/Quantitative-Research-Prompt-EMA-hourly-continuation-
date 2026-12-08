# EMA Hourly Continuation — F/USDT P20_89

**Symbol:** F/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 431 |
| net_profit_factor | 0.5612 |
| net_win_rate | 0.4617 |
| gross_profit_factor | 0.9160 |
| gross_win_rate | 0.4710 |
| sharpe_ratio | -5.3478 |
| sortino_ratio | -2.1146 |
| max_drawdown | 0.7551 |
| cagr | -0.6384 |
| net_avg_win | 48.3043 |
| net_avg_loss | -73.8353 |
| avg_hold_time_bars | 11.3689 |
| exposure | 0.4083 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
