# EMA Hourly Continuation — WOD/USDT P20_26

**Symbol:** WOD/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.1435 |
| net_win_rate | 0.3276 |
| gross_profit_factor | 0.6898 |
| gross_win_rate | 0.3655 |
| sharpe_ratio | -14.4781 |
| sortino_ratio | -6.8447 |
| max_drawdown | 0.9949 |
| cagr | -0.9785 |
| net_avg_win | 8.7735 |
| net_avg_loss | -29.7821 |
| avg_hold_time_bars | 2.5483 |
| exposure | 0.1232 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
