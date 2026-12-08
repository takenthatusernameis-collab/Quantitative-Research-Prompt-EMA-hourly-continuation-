# EMA Hourly Continuation — FORT/USDT P89_100

**Symbol:** FORT/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 325 |
| net_profit_factor | 0.2164 |
| net_win_rate | 0.3323 |
| gross_profit_factor | 0.6007 |
| gross_win_rate | 0.3723 |
| sharpe_ratio | -9.4968 |
| sortino_ratio | -3.3155 |
| max_drawdown | 0.9041 |
| cagr | -0.8149 |
| net_avg_win | 23.0860 |
| net_avg_loss | -53.0860 |
| avg_hold_time_bars | 4.8000 |
| exposure | 0.1290 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
