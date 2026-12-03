# EMA Hourly Continuation — ESE/USDT P12_200

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 336 |
| net_profit_factor | 0.5649 |
| net_win_rate | 0.4256 |
| gross_profit_factor | 0.7322 |
| gross_win_rate | 0.4256 |
| sharpe_ratio | -3.2319 |
| sortino_ratio | -0.8285 |
| max_drawdown | 0.6674 |
| cagr | -0.3275 |
| net_avg_win | 57.2752 |
| net_avg_loss | -75.1177 |
| avg_hold_time_bars | 50.2917 |
| exposure | 0.7681 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
