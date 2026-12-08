# EMA Hourly Continuation — COW/USDT P21_200

**Symbol:** COW/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.8672 |
| net_win_rate | 0.5288 |
| gross_profit_factor | 1.1224 |
| gross_win_rate | 0.5288 |
| sharpe_ratio | -0.7608 |
| sortino_ratio | -0.2033 |
| max_drawdown | 0.2044 |
| cagr | -0.0919 |
| net_avg_win | 80.5935 |
| net_avg_loss | -104.2970 |
| avg_hold_time_bars | 38.4293 |
| exposure | 0.6068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
