# EMA Hourly Continuation — SD/USDT P34_50

**Symbol:** SD/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.2862 |
| net_win_rate | 0.3436 |
| gross_profit_factor | 0.6801 |
| gross_win_rate | 0.3807 |
| sharpe_ratio | -11.1517 |
| sortino_ratio | -4.7717 |
| max_drawdown | 0.9641 |
| cagr | -0.9081 |
| net_avg_win | 23.1184 |
| net_avg_loss | -42.2902 |
| avg_hold_time_bars | 3.7510 |
| exposure | 0.1507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
