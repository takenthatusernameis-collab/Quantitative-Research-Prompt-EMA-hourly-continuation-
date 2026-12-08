# EMA Hourly Continuation — LYX/USDT P20_21

**Symbol:** LYX/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 787 |
| net_profit_factor | 0.1572 |
| net_win_rate | 0.2287 |
| gross_profit_factor | 0.4594 |
| gross_win_rate | 0.2821 |
| sharpe_ratio | -21.1097 |
| sortino_ratio | -12.0471 |
| max_drawdown | 0.9999 |
| cagr | -0.9987 |
| net_avg_win | 10.3588 |
| net_avg_loss | -19.5445 |
| avg_hold_time_bars | 1.9822 |
| exposure | 0.1300 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
