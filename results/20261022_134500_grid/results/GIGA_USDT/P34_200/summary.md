# EMA Hourly Continuation — GIGA/USDT P34_200

**Symbol:** GIGA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.6724 |
| net_win_rate | 0.4563 |
| gross_profit_factor | 0.8577 |
| gross_win_rate | 0.4563 |
| sharpe_ratio | -2.5154 |
| sortino_ratio | -0.6904 |
| max_drawdown | 0.4122 |
| cagr | -0.2742 |
| net_avg_win | 78.0673 |
| net_avg_loss | -97.4495 |
| avg_hold_time_bars | 32.3641 |
| exposure | 0.5510 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
