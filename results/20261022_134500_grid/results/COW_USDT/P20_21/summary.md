# EMA Hourly Continuation — COW/USDT P20_21

**Symbol:** COW/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.1408 |
| net_win_rate | 0.3227 |
| gross_profit_factor | 0.6114 |
| gross_win_rate | 0.4482 |
| sharpe_ratio | -15.1301 |
| sortino_ratio | -7.4715 |
| max_drawdown | 0.9959 |
| cagr | -0.9813 |
| net_avg_win | 8.4537 |
| net_avg_loss | -28.6183 |
| avg_hold_time_bars | 2.8278 |
| exposure | 0.1398 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
