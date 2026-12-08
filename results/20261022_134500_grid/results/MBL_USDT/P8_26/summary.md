# EMA Hourly Continuation — MBL/USDT P8_26

**Symbol:** MBL/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 901 |
| net_profit_factor | 0.2004 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.5539 |
| gross_win_rate | 0.3629 |
| sharpe_ratio | -16.8975 |
| sortino_ratio | -9.8433 |
| max_drawdown | 0.9991 |
| cagr | -0.9940 |
| net_avg_win | 8.2089 |
| net_avg_loss | -20.9649 |
| avg_hold_time_bars | 4.6926 |
| exposure | 0.3495 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
