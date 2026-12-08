# EMA Hourly Continuation — KAIA/USDT P20_21

**Symbol:** KAIA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 684 |
| net_profit_factor | 0.1269 |
| net_win_rate | 0.2982 |
| gross_profit_factor | 0.8340 |
| gross_win_rate | 0.4225 |
| sharpe_ratio | -18.7255 |
| sortino_ratio | -10.3307 |
| max_drawdown | 0.9997 |
| cagr | -0.9968 |
| net_avg_win | 7.1206 |
| net_avg_loss | -23.8522 |
| avg_hold_time_bars | 1.9430 |
| exposure | 0.1098 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
