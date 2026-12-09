# EMA Hourly Continuation — DAO/USDT P21_34

**Symbol:** DAO/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 872 |
| net_profit_factor | 0.1578 |
| net_win_rate | 0.2397 |
| gross_profit_factor | 0.3714 |
| gross_win_rate | 0.2706 |
| sharpe_ratio | -20.5897 |
| sortino_ratio | -12.1051 |
| max_drawdown | 0.9998 |
| cagr | -0.9981 |
| net_avg_win | 8.9627 |
| net_avg_loss | -17.9055 |
| avg_hold_time_bars | 3.0768 |
| exposure | 0.2236 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
