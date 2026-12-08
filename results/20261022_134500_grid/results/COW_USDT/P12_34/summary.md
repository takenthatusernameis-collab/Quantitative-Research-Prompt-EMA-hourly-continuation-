# EMA Hourly Continuation — COW/USDT P12_34

**Symbol:** COW/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 579 |
| net_profit_factor | 0.4635 |
| net_win_rate | 0.4473 |
| gross_profit_factor | 0.8628 |
| gross_win_rate | 0.4629 |
| sharpe_ratio | -7.4283 |
| sortino_ratio | -3.4138 |
| max_drawdown | 0.9021 |
| cagr | -0.8062 |
| net_avg_win | 29.8977 |
| net_avg_loss | -52.2056 |
| avg_hold_time_bars | 6.2228 |
| exposure | 0.2978 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
