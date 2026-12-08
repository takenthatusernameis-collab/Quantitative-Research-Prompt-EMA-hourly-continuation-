# EMA Hourly Continuation — MAV/USDT P12_89

**Symbol:** MAV/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.5440 |
| net_win_rate | 0.4174 |
| gross_profit_factor | 0.7907 |
| gross_win_rate | 0.4232 |
| sharpe_ratio | -5.2193 |
| sortino_ratio | -1.8377 |
| max_drawdown | 0.6995 |
| cagr | -0.5813 |
| net_avg_win | 57.9519 |
| net_avg_loss | -76.3196 |
| avg_hold_time_bars | 17.7362 |
| exposure | 0.5058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
