# EMA Hourly Continuation — AGI/USDT P21_50

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.3858 |
| net_win_rate | 0.4072 |
| gross_profit_factor | 0.6993 |
| gross_win_rate | 0.4094 |
| sharpe_ratio | -7.6361 |
| sortino_ratio | -3.0688 |
| max_drawdown | 0.8742 |
| cagr | -0.7778 |
| net_avg_win | 30.1211 |
| net_avg_loss | -53.6158 |
| avg_hold_time_bars | 7.2998 |
| exposure | 0.2719 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
