# EMA Hourly Continuation — TT/USDT P144_200

**Symbol:** TT/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 652 |
| net_profit_factor | 0.2137 |
| net_win_rate | 0.2393 |
| gross_profit_factor | 0.4287 |
| gross_win_rate | 0.2531 |
| sharpe_ratio | -12.0545 |
| sortino_ratio | -4.4362 |
| max_drawdown | 0.9965 |
| cagr | -0.8926 |
| net_avg_win | 17.3602 |
| net_avg_loss | -25.5488 |
| avg_hold_time_bars | 5.9985 |
| exposure | 0.1770 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
