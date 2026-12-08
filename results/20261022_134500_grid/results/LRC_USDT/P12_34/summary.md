# EMA Hourly Continuation — LRC/USDT P12_34

**Symbol:** LRC/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 851 |
| net_profit_factor | 0.3460 |
| net_win_rate | 0.3584 |
| gross_profit_factor | 0.6970 |
| gross_win_rate | 0.3831 |
| sharpe_ratio | -13.8509 |
| sortino_ratio | -7.7656 |
| max_drawdown | 0.9953 |
| cagr | -0.9792 |
| net_avg_win | 17.2592 |
| net_avg_loss | -27.8653 |
| avg_hold_time_bars | 4.0024 |
| exposure | 0.2838 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
