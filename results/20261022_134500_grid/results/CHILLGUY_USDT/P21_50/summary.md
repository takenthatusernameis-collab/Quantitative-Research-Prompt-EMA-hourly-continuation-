# EMA Hourly Continuation — CHILLGUY/USDT P21_50

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.4861 |
| net_win_rate | 0.4379 |
| gross_profit_factor | 0.8272 |
| gross_win_rate | 0.4532 |
| sharpe_ratio | -6.9133 |
| sortino_ratio | -3.0068 |
| max_drawdown | 0.8679 |
| cagr | -0.7689 |
| net_avg_win | 35.7506 |
| net_avg_loss | -57.2872 |
| avg_hold_time_bars | 4.7973 |
| exposure | 0.2091 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
