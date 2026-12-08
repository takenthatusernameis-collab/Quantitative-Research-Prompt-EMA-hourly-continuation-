# EMA Hourly Continuation — HSK/USDT P100_200

**Symbol:** HSK/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.3783 |
| net_win_rate | 0.3930 |
| gross_profit_factor | 0.7362 |
| gross_win_rate | 0.4080 |
| sharpe_ratio | -5.9889 |
| sortino_ratio | -1.6113 |
| max_drawdown | 0.6970 |
| cagr | -0.5677 |
| net_avg_win | 52.8248 |
| net_avg_loss | -90.4261 |
| avg_hold_time_bars | 12.6915 |
| exposure | 0.2109 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
