# EMA Hourly Continuation — GHX/USDT P8_50

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 623 |
| net_profit_factor | 0.3365 |
| net_win_rate | 0.3804 |
| gross_profit_factor | 0.6094 |
| gross_win_rate | 0.3933 |
| sharpe_ratio | -10.4331 |
| sortino_ratio | -4.9559 |
| max_drawdown | 0.9666 |
| cagr | -0.9156 |
| net_avg_win | 20.6739 |
| net_avg_loss | -37.7231 |
| avg_hold_time_bars | 7.7945 |
| exposure | 0.4047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
