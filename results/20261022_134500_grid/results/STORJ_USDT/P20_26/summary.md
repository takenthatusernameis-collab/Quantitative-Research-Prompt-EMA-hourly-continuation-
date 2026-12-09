# EMA Hourly Continuation — STORJ/USDT P20_26

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 681 |
| net_profit_factor | 0.1721 |
| net_win_rate | 0.2996 |
| gross_profit_factor | 0.6440 |
| gross_win_rate | 0.3612 |
| sharpe_ratio | -16.3693 |
| sortino_ratio | -8.4610 |
| max_drawdown | 0.9976 |
| cagr | -0.9879 |
| net_avg_win | 10.1650 |
| net_avg_loss | -25.2618 |
| avg_hold_time_bars | 2.6226 |
| exposure | 0.1488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
