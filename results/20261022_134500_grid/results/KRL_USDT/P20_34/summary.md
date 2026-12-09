# EMA Hourly Continuation — KRL/USDT P20_34

**Symbol:** KRL/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.0997 |
| net_win_rate | 0.2038 |
| gross_profit_factor | 0.5989 |
| gross_win_rate | 0.3758 |
| sharpe_ratio | -14.4233 |
| sortino_ratio | -5.7263 |
| max_drawdown | 0.9879 |
| cagr | -0.9601 |
| net_avg_win | 17.0883 |
| net_avg_loss | -43.8904 |
| avg_hold_time_bars | 7.9936 |
| exposure | 0.2092 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
