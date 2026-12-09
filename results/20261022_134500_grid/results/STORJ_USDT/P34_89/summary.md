# EMA Hourly Continuation — STORJ/USDT P34_89

**Symbol:** STORJ/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.4105 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.7737 |
| gross_win_rate | 0.4352 |
| sharpe_ratio | -6.7048 |
| sortino_ratio | -2.5984 |
| max_drawdown | 0.8254 |
| cagr | -0.7085 |
| net_avg_win | 33.3850 |
| net_avg_loss | -57.8545 |
| avg_hold_time_bars | 8.6406 |
| exposure | 0.2945 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
