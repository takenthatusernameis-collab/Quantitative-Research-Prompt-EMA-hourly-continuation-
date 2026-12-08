# EMA Hourly Continuation — BAN/USDT P21_89

**Symbol:** BAN/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 398 |
| net_profit_factor | 0.4570 |
| net_win_rate | 0.4196 |
| gross_profit_factor | 0.7945 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -6.5850 |
| sortino_ratio | -2.4615 |
| max_drawdown | 0.8272 |
| cagr | -0.7073 |
| net_avg_win | 41.0263 |
| net_avg_loss | -64.9040 |
| avg_hold_time_bars | 12.3191 |
| exposure | 0.4086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
