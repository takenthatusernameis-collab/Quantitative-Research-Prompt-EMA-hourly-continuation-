# EMA Hourly Continuation — MBL/USDT P21_89

**Symbol:** MBL/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 468 |
| net_profit_factor | 0.2478 |
| net_win_rate | 0.3761 |
| gross_profit_factor | 0.5626 |
| gross_win_rate | 0.3932 |
| sharpe_ratio | -9.4653 |
| sortino_ratio | -3.8874 |
| max_drawdown | 0.9351 |
| cagr | -0.8604 |
| net_avg_win | 17.4788 |
| net_avg_loss | -42.5231 |
| avg_hold_time_bars | 11.0833 |
| exposure | 0.4287 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
