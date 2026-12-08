# EMA Hourly Continuation — ORAI/USDT P20_21

**Symbol:** ORAI/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 700 |
| net_profit_factor | 0.1573 |
| net_win_rate | 0.3014 |
| gross_profit_factor | 0.6045 |
| gross_win_rate | 0.3600 |
| sharpe_ratio | -16.7758 |
| sortino_ratio | -8.8021 |
| max_drawdown | 0.9987 |
| cagr | -0.9923 |
| net_avg_win | 8.8353 |
| net_avg_loss | -24.2362 |
| avg_hold_time_bars | 1.9829 |
| exposure | 0.1157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
