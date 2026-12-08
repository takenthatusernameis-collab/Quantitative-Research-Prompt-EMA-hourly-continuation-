# EMA Hourly Continuation — HSK/USDT P26_200

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.4426 |
| net_win_rate | 0.4120 |
| gross_profit_factor | 0.7249 |
| gross_win_rate | 0.4292 |
| sharpe_ratio | -5.0173 |
| sortino_ratio | -1.4320 |
| max_drawdown | 0.6346 |
| cagr | -0.5108 |
| net_avg_win | 51.9037 |
| net_avg_loss | -82.1686 |
| avg_hold_time_bars | 26.9957 |
| exposure | 0.5200 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
