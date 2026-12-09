# EMA Hourly Continuation — DAO/USDT P34_55

**Symbol:** DAO/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 679 |
| net_profit_factor | 0.1652 |
| net_win_rate | 0.2430 |
| gross_profit_factor | 0.3715 |
| gross_win_rate | 0.2769 |
| sharpe_ratio | -17.6743 |
| sortino_ratio | -9.1310 |
| max_drawdown | 0.9987 |
| cagr | -0.9920 |
| net_avg_win | 11.9788 |
| net_avg_loss | -23.2743 |
| avg_hold_time_bars | 3.4168 |
| exposure | 0.1933 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
