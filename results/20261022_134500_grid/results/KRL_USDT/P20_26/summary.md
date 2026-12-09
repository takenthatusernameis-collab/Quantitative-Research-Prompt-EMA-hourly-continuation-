# EMA Hourly Continuation — KRL/USDT P20_26

**Symbol:** KRL/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 333 |
| net_profit_factor | 0.0635 |
| net_win_rate | 0.1471 |
| gross_profit_factor | 0.5298 |
| gross_win_rate | 0.3544 |
| sharpe_ratio | -16.2243 |
| sortino_ratio | -7.0096 |
| max_drawdown | 0.9951 |
| cagr | -0.9794 |
| net_avg_win | 13.7770 |
| net_avg_loss | -37.4152 |
| avg_hold_time_bars | 7.7207 |
| exposure | 0.2142 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
