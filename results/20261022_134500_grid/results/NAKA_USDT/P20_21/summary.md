# EMA Hourly Continuation — NAKA/USDT P20_21

**Symbol:** NAKA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 574 |
| net_profit_factor | 0.1221 |
| net_win_rate | 0.2735 |
| gross_profit_factor | 0.5050 |
| gross_win_rate | 0.3449 |
| sharpe_ratio | -17.5173 |
| sortino_ratio | -8.7702 |
| max_drawdown | 0.9991 |
| cagr | -0.9941 |
| net_avg_win | 8.8529 |
| net_avg_loss | -27.2929 |
| avg_hold_time_bars | 2.4233 |
| exposure | 0.1159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
