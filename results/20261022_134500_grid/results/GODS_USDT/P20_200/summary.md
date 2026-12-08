# EMA Hourly Continuation — GODS/USDT P20_200

**Symbol:** GODS/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 215 |
| net_profit_factor | 0.7042 |
| net_win_rate | 0.5023 |
| gross_profit_factor | 1.0034 |
| gross_win_rate | 0.5023 |
| sharpe_ratio | -2.1130 |
| sortino_ratio | -0.5917 |
| max_drawdown | 0.3174 |
| cagr | -0.2433 |
| net_avg_win | 69.9745 |
| net_avg_loss | -100.2927 |
| avg_hold_time_bars | 31.0651 |
| exposure | 0.5566 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
