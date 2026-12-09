# EMA Hourly Continuation — BRISE/USDT P8_26

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 985 |
| net_profit_factor | 0.2700 |
| net_win_rate | 0.2863 |
| gross_profit_factor | 0.4986 |
| gross_win_rate | 0.2873 |
| sharpe_ratio | -17.5785 |
| sortino_ratio | -10.7263 |
| max_drawdown | 0.9991 |
| cagr | -0.9938 |
| net_avg_win | 13.1050 |
| net_avg_loss | -19.4682 |
| avg_hold_time_bars | 2.8619 |
| exposure | 0.2349 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
