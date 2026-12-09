# EMA Hourly Continuation — SPA/USDT P8_21

**Symbol:** SPA/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 673 |
| net_profit_factor | 0.2685 |
| net_win_rate | 0.3432 |
| gross_profit_factor | 0.7139 |
| gross_win_rate | 0.3715 |
| sharpe_ratio | -13.8535 |
| sortino_ratio | -6.9610 |
| max_drawdown | 0.9929 |
| cagr | -0.9724 |
| net_avg_win | 15.7709 |
| net_avg_loss | -30.7014 |
| avg_hold_time_bars | 4.8707 |
| exposure | 0.2732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
