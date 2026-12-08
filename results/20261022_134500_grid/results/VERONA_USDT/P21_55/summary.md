# EMA Hourly Continuation — VERONA/USDT P21_55

**Symbol:** VERONA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 406 |
| net_profit_factor | 0.3865 |
| net_win_rate | 0.3842 |
| gross_profit_factor | 0.6932 |
| gross_win_rate | 0.4089 |
| sharpe_ratio | -7.9600 |
| sortino_ratio | -3.0776 |
| max_drawdown | 0.8767 |
| cagr | -0.7757 |
| net_avg_win | 35.1699 |
| net_avg_loss | -56.7823 |
| avg_hold_time_bars | 6.4901 |
| exposure | 0.2196 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
