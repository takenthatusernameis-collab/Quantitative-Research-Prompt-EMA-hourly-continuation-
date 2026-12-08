# EMA Hourly Continuation — NAKA/USDT P21_26

**Symbol:** NAKA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 555 |
| net_profit_factor | 0.2258 |
| net_win_rate | 0.3387 |
| gross_profit_factor | 0.6631 |
| gross_win_rate | 0.3982 |
| sharpe_ratio | -14.1511 |
| sortino_ratio | -6.5717 |
| max_drawdown | 0.9941 |
| cagr | -0.9763 |
| net_avg_win | 15.4252 |
| net_avg_loss | -34.9881 |
| avg_hold_time_bars | 2.6054 |
| exposure | 0.1205 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
