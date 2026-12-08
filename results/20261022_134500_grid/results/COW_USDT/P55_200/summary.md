# EMA Hourly Continuation — COW/USDT P55_200

**Symbol:** COW/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 186 |
| net_profit_factor | 0.6902 |
| net_win_rate | 0.4785 |
| gross_profit_factor | 0.9301 |
| gross_win_rate | 0.4785 |
| sharpe_ratio | -2.1452 |
| sortino_ratio | -0.5588 |
| max_drawdown | 0.3579 |
| cagr | -0.2299 |
| net_avg_win | 75.7960 |
| net_avg_loss | -100.7619 |
| avg_hold_time_bars | 24.6989 |
| exposure | 0.3798 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
