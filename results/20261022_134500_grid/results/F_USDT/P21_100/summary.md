# EMA Hourly Continuation — F/USDT P21_100

**Symbol:** F/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.5908 |
| net_win_rate | 0.4668 |
| gross_profit_factor | 0.9413 |
| gross_win_rate | 0.4775 |
| sharpe_ratio | -4.6034 |
| sortino_ratio | -1.7031 |
| max_drawdown | 0.6773 |
| cagr | -0.5567 |
| net_avg_win | 55.1116 |
| net_avg_loss | -81.6839 |
| avg_hold_time_bars | 14.8780 |
| exposure | 0.4674 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
