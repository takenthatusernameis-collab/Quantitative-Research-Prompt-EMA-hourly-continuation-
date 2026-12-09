# EMA Hourly Continuation — KRL/USDT P12_100

**Symbol:** KRL/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.3864 |
| net_win_rate | 0.4640 |
| gross_profit_factor | 1.0607 |
| gross_win_rate | 0.5135 |
| sharpe_ratio | -5.5876 |
| sortino_ratio | -1.5707 |
| max_drawdown | 0.7055 |
| cagr | -0.5644 |
| net_avg_win | 41.5619 |
| net_avg_loss | -93.0902 |
| avg_hold_time_bars | 30.1532 |
| exposure | 0.5578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
