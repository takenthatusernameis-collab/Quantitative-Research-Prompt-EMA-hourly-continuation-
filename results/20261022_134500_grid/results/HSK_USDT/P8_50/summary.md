# EMA Hourly Continuation — HSK/USDT P8_50

**Symbol:** HSK/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.4231 |
| net_win_rate | 0.4126 |
| gross_profit_factor | 0.7915 |
| gross_win_rate | 0.4512 |
| sharpe_ratio | -8.3574 |
| sortino_ratio | -3.5080 |
| max_drawdown | 0.9183 |
| cagr | -0.8313 |
| net_avg_win | 33.0347 |
| net_avg_loss | -54.8414 |
| avg_hold_time_bars | 11.9309 |
| exposure | 0.4852 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
