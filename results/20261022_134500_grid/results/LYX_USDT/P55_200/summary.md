# EMA Hourly Continuation — LYX/USDT P55_200

**Symbol:** LYX/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.6248 |
| net_win_rate | 0.4556 |
| gross_profit_factor | 0.8214 |
| gross_win_rate | 0.4556 |
| sharpe_ratio | -3.1107 |
| sortino_ratio | -0.9782 |
| max_drawdown | 0.4850 |
| cagr | -0.3708 |
| net_avg_win | 63.6234 |
| net_avg_loss | -85.1997 |
| avg_hold_time_bars | 15.2074 |
| exposure | 0.3422 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
