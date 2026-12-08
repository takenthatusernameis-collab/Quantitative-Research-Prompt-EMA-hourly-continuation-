# EMA Hourly Continuation — XRD/USDT P20_34

**Symbol:** XRD/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.3103 |
| net_win_rate | 0.3497 |
| gross_profit_factor | 0.6555 |
| gross_win_rate | 0.3649 |
| sharpe_ratio | -12.1755 |
| sortino_ratio | -5.6965 |
| max_drawdown | 0.9811 |
| cagr | -0.9449 |
| net_avg_win | 21.3248 |
| net_avg_loss | -36.9496 |
| avg_hold_time_bars | 4.4139 |
| exposure | 0.2177 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
