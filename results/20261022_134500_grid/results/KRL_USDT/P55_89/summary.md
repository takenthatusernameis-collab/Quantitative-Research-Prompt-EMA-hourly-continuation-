# EMA Hourly Continuation — KRL/USDT P55_89

**Symbol:** KRL/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 200 |
| net_profit_factor | 0.1487 |
| net_win_rate | 0.2750 |
| gross_profit_factor | 0.8325 |
| gross_win_rate | 0.4300 |
| sharpe_ratio | -9.9850 |
| sortino_ratio | -2.9873 |
| max_drawdown | 0.9023 |
| cagr | -0.8169 |
| net_avg_win | 28.6488 |
| net_avg_loss | -73.0938 |
| avg_hold_time_bars | 9.2500 |
| exposure | 0.1542 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
