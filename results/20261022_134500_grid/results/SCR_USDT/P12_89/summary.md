# EMA Hourly Continuation — SCR/USDT P12_89

**Symbol:** SCR/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 425 |
| net_profit_factor | 0.6527 |
| net_win_rate | 0.4918 |
| gross_profit_factor | 1.0092 |
| gross_win_rate | 0.5035 |
| sharpe_ratio | -3.7049 |
| sortino_ratio | -1.4523 |
| max_drawdown | 0.6469 |
| cagr | -0.5033 |
| net_avg_win | 55.4359 |
| net_avg_loss | -82.1819 |
| avg_hold_time_bars | 13.8659 |
| exposure | 0.4911 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
