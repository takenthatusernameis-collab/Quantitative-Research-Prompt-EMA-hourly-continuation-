# EMA Hourly Continuation — DYM/USDT P21_34

**Symbol:** DYM/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 545 |
| net_profit_factor | 0.4181 |
| net_win_rate | 0.4716 |
| gross_profit_factor | 0.9642 |
| gross_win_rate | 0.5028 |
| sharpe_ratio | -7.5726 |
| sortino_ratio | -3.3693 |
| max_drawdown | 0.9020 |
| cagr | -0.8129 |
| net_avg_win | 25.1468 |
| net_avg_loss | -53.6666 |
| avg_hold_time_bars | 3.4991 |
| exposure | 0.1589 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
