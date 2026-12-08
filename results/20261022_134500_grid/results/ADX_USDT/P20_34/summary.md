# EMA Hourly Continuation — ADX/USDT P20_34

**Symbol:** ADX/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 492 |
| net_profit_factor | 0.2841 |
| net_win_rate | 0.4106 |
| gross_profit_factor | 0.8988 |
| gross_win_rate | 0.4593 |
| sharpe_ratio | -11.1241 |
| sortino_ratio | -4.8029 |
| max_drawdown | 0.9710 |
| cagr | -0.9218 |
| net_avg_win | 19.0499 |
| net_avg_loss | -46.7014 |
| avg_hold_time_bars | 3.4898 |
| exposure | 0.1431 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
