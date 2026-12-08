# EMA Hourly Continuation — MAV/USDT P20_89

**Symbol:** MAV/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 344 |
| net_profit_factor | 0.5660 |
| net_win_rate | 0.4360 |
| gross_profit_factor | 0.8633 |
| gross_win_rate | 0.4506 |
| sharpe_ratio | -4.8546 |
| sortino_ratio | -1.7198 |
| max_drawdown | 0.6775 |
| cagr | -0.5543 |
| net_avg_win | 58.4518 |
| net_avg_loss | -79.8546 |
| avg_hold_time_bars | 14.3808 |
| exposure | 0.4089 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
