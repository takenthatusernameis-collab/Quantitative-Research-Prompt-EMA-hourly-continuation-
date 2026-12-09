# EMA Hourly Continuation — SD/USDT P8_200

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.6604 |
| net_win_rate | 0.4798 |
| gross_profit_factor | 0.9083 |
| gross_win_rate | 0.4798 |
| sharpe_ratio | -2.9512 |
| sortino_ratio | -1.0056 |
| max_drawdown | 0.5143 |
| cagr | -0.3770 |
| net_avg_win | 60.5835 |
| net_avg_loss | -84.5957 |
| avg_hold_time_bars | 26.2773 |
| exposure | 0.6973 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
