# EMA Hourly Continuation — MBL/USDT P26_89

**Symbol:** MBL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.2709 |
| net_win_rate | 0.3612 |
| gross_profit_factor | 0.5810 |
| gross_win_rate | 0.3792 |
| sharpe_ratio | -9.7172 |
| sortino_ratio | -3.9116 |
| max_drawdown | 0.9337 |
| cagr | -0.8582 |
| net_avg_win | 21.6603 |
| net_avg_loss | -45.2008 |
| avg_hold_time_bars | 10.7585 |
| exposure | 0.3939 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
