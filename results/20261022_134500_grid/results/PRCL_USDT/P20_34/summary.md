# EMA Hourly Continuation — PRCL/USDT P20_34

**Symbol:** PRCL/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 678 |
| net_profit_factor | 0.4363 |
| net_win_rate | 0.4012 |
| gross_profit_factor | 0.8021 |
| gross_win_rate | 0.4336 |
| sharpe_ratio | -10.3233 |
| sortino_ratio | -5.1465 |
| max_drawdown | 0.9696 |
| cagr | -0.9199 |
| net_avg_win | 27.5875 |
| net_avg_loss | -42.3584 |
| avg_hold_time_bars | 2.6962 |
| exposure | 0.1511 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
