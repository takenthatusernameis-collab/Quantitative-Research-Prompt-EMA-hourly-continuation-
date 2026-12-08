# EMA Hourly Continuation — BAN/USDT P8_50

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 605 |
| net_profit_factor | 0.4337 |
| net_win_rate | 0.4050 |
| gross_profit_factor | 0.7462 |
| gross_win_rate | 0.4281 |
| sharpe_ratio | -8.9463 |
| sortino_ratio | -4.1816 |
| max_drawdown | 0.9437 |
| cagr | -0.8719 |
| net_avg_win | 29.3899 |
| net_avg_loss | -46.1144 |
| avg_hold_time_bars | 8.7785 |
| exposure | 0.4426 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
