# EMA Hourly Continuation — MAV/USDT P20_200

**Symbol:** MAV/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 195 |
| net_profit_factor | 0.7703 |
| net_win_rate | 0.4974 |
| gross_profit_factor | 1.0230 |
| gross_win_rate | 0.5026 |
| sharpe_ratio | -1.5789 |
| sortino_ratio | -0.4200 |
| max_drawdown | 0.3093 |
| cagr | -0.1802 |
| net_avg_win | 82.9733 |
| net_avg_loss | -106.6149 |
| avg_hold_time_bars | 42.3487 |
| exposure | 0.6826 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
