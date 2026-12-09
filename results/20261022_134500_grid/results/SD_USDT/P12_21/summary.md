# EMA Hourly Continuation — SD/USDT P12_21

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 735 |
| net_profit_factor | 0.2637 |
| net_win_rate | 0.3524 |
| gross_profit_factor | 0.6017 |
| gross_win_rate | 0.3850 |
| sharpe_ratio | -13.8623 |
| sortino_ratio | -7.1740 |
| max_drawdown | 0.9941 |
| cagr | -0.9756 |
| net_avg_win | 13.7460 |
| net_avg_loss | -28.3633 |
| avg_hold_time_bars | 3.4177 |
| exposure | 0.2077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
