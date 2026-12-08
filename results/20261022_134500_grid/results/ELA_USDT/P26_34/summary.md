# EMA Hourly Continuation — ELA/USDT P26_34

**Symbol:** ELA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 642 |
| net_profit_factor | 0.1765 |
| net_win_rate | 0.3037 |
| gross_profit_factor | 0.5002 |
| gross_win_rate | 0.3520 |
| sharpe_ratio | -15.3954 |
| sortino_ratio | -7.6733 |
| max_drawdown | 0.9959 |
| cagr | -0.9817 |
| net_avg_win | 10.9450 |
| net_avg_loss | -27.0531 |
| avg_hold_time_bars | 2.6324 |
| exposure | 0.1408 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
