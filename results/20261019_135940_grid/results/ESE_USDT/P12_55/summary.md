# EMA Hourly Continuation — ESE/USDT P12_55

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 878 |
| net_profit_factor | 0.5138 |
| net_win_rate | 0.4579 |
| gross_profit_factor | 0.8093 |
| gross_win_rate | 0.4647 |
| sharpe_ratio | -6.0104 |
| sortino_ratio | -2.4797 |
| max_drawdown | 0.9590 |
| cagr | -0.7111 |
| net_avg_win | 25.1295 |
| net_avg_loss | -41.3021 |
| avg_hold_time_bars | 10.5661 |
| exposure | 0.4217 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
