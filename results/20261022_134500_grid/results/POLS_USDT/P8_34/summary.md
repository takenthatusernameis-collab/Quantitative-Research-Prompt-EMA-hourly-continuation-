# EMA Hourly Continuation — POLS/USDT P8_34

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 839 |
| net_profit_factor | 0.3309 |
| net_win_rate | 0.3349 |
| gross_profit_factor | 0.5972 |
| gross_win_rate | 0.3445 |
| sharpe_ratio | -14.0070 |
| sortino_ratio | -7.7786 |
| max_drawdown | 0.9946 |
| cagr | -0.9774 |
| net_avg_win | 17.5008 |
| net_avg_loss | -26.6347 |
| avg_hold_time_bars | 5.9559 |
| exposure | 0.4164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
