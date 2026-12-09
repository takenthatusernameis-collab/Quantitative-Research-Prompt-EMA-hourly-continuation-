# EMA Hourly Continuation — HFT/USDT P20_100

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.5957 |
| net_win_rate | 0.4648 |
| gross_profit_factor | 0.9000 |
| gross_win_rate | 0.4670 |
| sharpe_ratio | -4.6641 |
| sortino_ratio | -1.8676 |
| max_drawdown | 0.7249 |
| cagr | -0.5968 |
| net_avg_win | 49.9043 |
| net_avg_loss | -72.7477 |
| avg_hold_time_bars | 10.8811 |
| exposure | 0.4083 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
