# EMA Hourly Continuation — F/USDT P50_55

**Symbol:** F/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.2162 |
| net_win_rate | 0.3412 |
| gross_profit_factor | 0.6526 |
| gross_win_rate | 0.4179 |
| sharpe_ratio | -12.9648 |
| sortino_ratio | -5.5949 |
| max_drawdown | 0.9848 |
| cagr | -0.9527 |
| net_avg_win | 16.9718 |
| net_avg_loss | -40.6555 |
| avg_hold_time_bars | 2.7207 |
| exposure | 0.1063 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
