# EMA Hourly Continuation — HFT/USDT P20_144

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.6905 |
| net_win_rate | 0.4902 |
| gross_profit_factor | 0.9803 |
| gross_win_rate | 0.4935 |
| sharpe_ratio | -2.6251 |
| sortino_ratio | -0.8740 |
| max_drawdown | 0.4374 |
| cagr | -0.3374 |
| net_avg_win | 64.4916 |
| net_avg_loss | -89.8063 |
| avg_hold_time_bars | 21.9608 |
| exposure | 0.5554 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
