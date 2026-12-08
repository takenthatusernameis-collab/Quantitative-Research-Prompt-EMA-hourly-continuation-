# EMA Hourly Continuation — MBL/USDT P26_34

**Symbol:** MBL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 620 |
| net_profit_factor | 0.0832 |
| net_win_rate | 0.2435 |
| gross_profit_factor | 0.3816 |
| gross_win_rate | 0.2887 |
| sharpe_ratio | -18.3868 |
| sortino_ratio | -9.4023 |
| max_drawdown | 0.9992 |
| cagr | -0.9940 |
| net_avg_win | 6.0077 |
| net_avg_loss | -23.2380 |
| avg_hold_time_bars | 4.3710 |
| exposure | 0.2240 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
