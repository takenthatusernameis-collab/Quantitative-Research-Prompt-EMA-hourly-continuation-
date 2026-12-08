# EMA Hourly Continuation — MAVIA/USDT P21_89

**Symbol:** MAVIA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.5455 |
| net_win_rate | 0.4541 |
| gross_profit_factor | 0.8655 |
| gross_win_rate | 0.4631 |
| sharpe_ratio | -5.6347 |
| sortino_ratio | -2.2631 |
| max_drawdown | 0.7921 |
| cagr | -0.6713 |
| net_avg_win | 46.2446 |
| net_avg_loss | -70.5315 |
| avg_hold_time_bars | 10.9754 |
| exposure | 0.4088 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
