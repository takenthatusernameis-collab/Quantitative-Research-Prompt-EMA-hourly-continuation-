# EMA Hourly Continuation — PONKE/USDT P26_34

**Symbol:** PONKE/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.3001 |
| net_win_rate | 0.3053 |
| gross_profit_factor | 0.7171 |
| gross_win_rate | 0.3308 |
| sharpe_ratio | -15.2452 |
| sortino_ratio | -7.6428 |
| max_drawdown | 0.9960 |
| cagr | -0.9815 |
| net_avg_win | 21.0410 |
| net_avg_loss | -30.8027 |
| avg_hold_time_bars | 2.5865 |
| exposure | 0.1422 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
