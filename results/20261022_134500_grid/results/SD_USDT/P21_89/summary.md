# EMA Hourly Continuation — SD/USDT P21_89

**Symbol:** SD/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.4437 |
| net_win_rate | 0.4021 |
| gross_profit_factor | 0.6907 |
| gross_win_rate | 0.4098 |
| sharpe_ratio | -6.4151 |
| sortino_ratio | -2.3856 |
| max_drawdown | 0.8053 |
| cagr | -0.6847 |
| net_avg_win | 40.7364 |
| net_avg_loss | -61.7395 |
| avg_hold_time_bars | 11.2242 |
| exposure | 0.3600 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
