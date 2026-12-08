# EMA Hourly Continuation — MBL/USDT P12_21

**Symbol:** MBL/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 862 |
| net_profit_factor | 0.1434 |
| net_win_rate | 0.2761 |
| gross_profit_factor | 0.5315 |
| gross_win_rate | 0.3225 |
| sharpe_ratio | -20.1564 |
| sortino_ratio | -11.8822 |
| max_drawdown | 0.9998 |
| cagr | -0.9982 |
| net_avg_win | 7.0313 |
| net_avg_loss | -18.7049 |
| avg_hold_time_bars | 3.6427 |
| exposure | 0.2595 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
