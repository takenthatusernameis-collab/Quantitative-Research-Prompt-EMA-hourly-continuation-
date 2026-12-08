# EMA Hourly Continuation — LRC/USDT P12_26

**Symbol:** LRC/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 933 |
| net_profit_factor | 0.3156 |
| net_win_rate | 0.3344 |
| gross_profit_factor | 0.6920 |
| gross_win_rate | 0.3708 |
| sharpe_ratio | -16.4109 |
| sortino_ratio | -9.7005 |
| max_drawdown | 0.9988 |
| cagr | -0.9926 |
| net_avg_win | 14.7607 |
| net_avg_loss | -23.4998 |
| avg_hold_time_bars | 3.0000 |
| exposure | 0.2333 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
