# EMA Hourly Continuation — ALEPH/USDT P144_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 209 |
| net_profit_factor | 0.4232 |
| net_win_rate | 0.4354 |
| gross_profit_factor | 0.8069 |
| gross_win_rate | 0.4402 |
| sharpe_ratio | -5.1081 |
| sortino_ratio | -1.4134 |
| max_drawdown | 0.6217 |
| cagr | -0.5030 |
| net_avg_win | 49.6785 |
| net_avg_loss | -90.5302 |
| avg_hold_time_bars | 6.0096 |
| exposure | 0.1047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
