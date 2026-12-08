# EMA Hourly Continuation — GAS/USDT P12_50

**Symbol:** GAS/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 569 |
| net_profit_factor | 0.3934 |
| net_win_rate | 0.4130 |
| gross_profit_factor | 0.7883 |
| gross_win_rate | 0.4499 |
| sharpe_ratio | -8.8526 |
| sortino_ratio | -4.0181 |
| max_drawdown | 0.9363 |
| cagr | -0.8633 |
| net_avg_win | 25.7938 |
| net_avg_loss | -46.1280 |
| avg_hold_time_bars | 8.1757 |
| exposure | 0.3877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
