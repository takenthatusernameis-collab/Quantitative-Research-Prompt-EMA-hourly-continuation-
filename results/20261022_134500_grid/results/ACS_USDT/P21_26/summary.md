# EMA Hourly Continuation — ACS/USDT P21_26

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 778 |
| net_profit_factor | 0.1633 |
| net_win_rate | 0.2506 |
| gross_profit_factor | 0.5831 |
| gross_win_rate | 0.3162 |
| sharpe_ratio | -19.4244 |
| sortino_ratio | -10.8399 |
| max_drawdown | 0.9997 |
| cagr | -0.9969 |
| net_avg_win | 10.0076 |
| net_avg_loss | -20.4941 |
| avg_hold_time_bars | 2.8676 |
| exposure | 0.1844 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
