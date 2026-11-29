# EMA Hourly Continuation — TT/USDT P12_21

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1538 |
| net_profit_factor | 0.1491 |
| net_win_rate | 0.2659 |
| gross_profit_factor | 0.4709 |
| gross_win_rate | 0.2945 |
| sharpe_ratio | -18.9519 |
| sortino_ratio | -10.7634 |
| max_drawdown | 1.0000 |
| cagr | -0.9962 |
| net_avg_win | 4.2851 |
| net_avg_loss | -10.4097 |
| avg_hold_time_bars | 3.7425 |
| exposure | 0.2605 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
