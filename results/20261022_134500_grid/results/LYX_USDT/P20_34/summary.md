# EMA Hourly Continuation — LYX/USDT P20_34

**Symbol:** LYX/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 743 |
| net_profit_factor | 0.2892 |
| net_win_rate | 0.3203 |
| gross_profit_factor | 0.5304 |
| gross_win_rate | 0.3419 |
| sharpe_ratio | -14.2200 |
| sortino_ratio | -7.4552 |
| max_drawdown | 0.9945 |
| cagr | -0.9768 |
| net_avg_win | 16.9993 |
| net_avg_loss | -27.6994 |
| avg_hold_time_bars | 2.9771 |
| exposure | 0.1843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
