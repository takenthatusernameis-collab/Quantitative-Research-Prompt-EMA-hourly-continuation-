# EMA Hourly Continuation — ACS/USDT P89_100

**Symbol:** ACS/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.1566 |
| net_win_rate | 0.2751 |
| gross_profit_factor | 0.4310 |
| gross_win_rate | 0.3158 |
| sharpe_ratio | -13.5796 |
| sortino_ratio | -5.5222 |
| max_drawdown | 0.9845 |
| cagr | -0.9510 |
| net_avg_win | 15.8941 |
| net_avg_loss | -38.5230 |
| avg_hold_time_bars | 3.7990 |
| exposure | 0.1313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
