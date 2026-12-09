# EMA Hourly Continuation — COQ/USDT P21_89

**Symbol:** COQ/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 496 |
| net_profit_factor | 0.4709 |
| net_win_rate | 0.3629 |
| gross_profit_factor | 0.6558 |
| gross_win_rate | 0.3629 |
| sharpe_ratio | -8.3026 |
| sortino_ratio | -3.5231 |
| max_drawdown | 0.9022 |
| cagr | -0.8150 |
| net_avg_win | 44.5411 |
| net_avg_loss | -53.8805 |
| avg_hold_time_bars | 8.3488 |
| exposure | 0.3451 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
