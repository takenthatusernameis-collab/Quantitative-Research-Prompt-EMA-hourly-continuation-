# EMA Hourly Continuation — COW/USDT P8_34

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.4882 |
| net_win_rate | 0.4635 |
| gross_profit_factor | 0.8811 |
| gross_win_rate | 0.4762 |
| sharpe_ratio | -6.7502 |
| sortino_ratio | -3.2363 |
| max_drawdown | 0.8838 |
| cagr | -0.7850 |
| net_avg_win | 28.7522 |
| net_avg_loss | -50.8817 |
| avg_hold_time_bars | 7.6603 |
| exposure | 0.3989 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
