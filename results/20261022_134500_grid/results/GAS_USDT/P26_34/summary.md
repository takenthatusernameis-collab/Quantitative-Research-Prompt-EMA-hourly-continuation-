# EMA Hourly Continuation — GAS/USDT P26_34

**Symbol:** GAS/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 576 |
| net_profit_factor | 0.1507 |
| net_win_rate | 0.3160 |
| gross_profit_factor | 0.6445 |
| gross_win_rate | 0.3924 |
| sharpe_ratio | -14.9880 |
| sortino_ratio | -7.2203 |
| max_drawdown | 0.9945 |
| cagr | -0.9773 |
| net_avg_win | 9.6914 |
| net_avg_loss | -29.7157 |
| avg_hold_time_bars | 3.3212 |
| exposure | 0.1594 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
