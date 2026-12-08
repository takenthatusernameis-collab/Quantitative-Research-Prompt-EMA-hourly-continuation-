# EMA Hourly Continuation — ADX/USDT P20_89

**Symbol:** ADX/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.6285 |
| net_win_rate | 0.5143 |
| gross_profit_factor | 1.1496 |
| gross_win_rate | 0.5429 |
| sharpe_ratio | -3.2135 |
| sortino_ratio | -1.0948 |
| max_drawdown | 0.5232 |
| cagr | -0.4047 |
| net_avg_win | 53.1109 |
| net_avg_loss | -89.4749 |
| avg_hold_time_bars | 14.2381 |
| exposure | 0.3738 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
