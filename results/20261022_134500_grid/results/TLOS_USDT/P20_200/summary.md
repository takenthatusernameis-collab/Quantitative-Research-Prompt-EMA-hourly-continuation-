# EMA Hourly Continuation — TLOS/USDT P20_200

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 118 |
| net_profit_factor | 1.0230 |
| net_win_rate | 0.5678 |
| gross_profit_factor | 1.3682 |
| gross_win_rate | 0.5847 |
| sharpe_ratio | 0.1449 |
| sortino_ratio | 0.0305 |
| max_drawdown | 0.1949 |
| cagr | 0.0093 |
| net_avg_win | 84.5503 |
| net_avg_loss | -108.5815 |
| avg_hold_time_bars | 70.8390 |
| exposure | 0.6966 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
