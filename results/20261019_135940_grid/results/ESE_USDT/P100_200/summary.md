# EMA Hourly Continuation — ESE/USDT P100_200

**Symbol:** ESE/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 347 |
| net_profit_factor | 0.5846 |
| net_win_rate | 0.4553 |
| gross_profit_factor | 0.8248 |
| gross_win_rate | 0.4553 |
| sharpe_ratio | -3.0245 |
| sortino_ratio | -0.7897 |
| max_drawdown | 0.6461 |
| cagr | -0.3163 |
| net_avg_win | 54.7868 |
| net_avg_loss | -78.3444 |
| avg_hold_time_bars | 14.2968 |
| exposure | 0.2255 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
