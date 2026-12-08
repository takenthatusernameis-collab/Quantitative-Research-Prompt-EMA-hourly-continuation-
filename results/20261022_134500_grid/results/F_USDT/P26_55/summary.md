# EMA Hourly Continuation — F/USDT P26_55

**Symbol:** F/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 468 |
| net_profit_factor | 0.4747 |
| net_win_rate | 0.4316 |
| gross_profit_factor | 0.8756 |
| gross_win_rate | 0.4551 |
| sharpe_ratio | -7.5850 |
| sortino_ratio | -3.1444 |
| max_drawdown | 0.8830 |
| cagr | -0.7873 |
| net_avg_win | 39.3751 |
| net_avg_loss | -62.9852 |
| avg_hold_time_bars | 6.8205 |
| exposure | 0.2660 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
