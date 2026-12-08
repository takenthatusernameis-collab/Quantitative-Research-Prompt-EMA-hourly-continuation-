# EMA Hourly Continuation — MBL/USDT P12_100

**Symbol:** MBL/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.2540 |
| net_win_rate | 0.3655 |
| gross_profit_factor | 0.5555 |
| gross_win_rate | 0.3819 |
| sharpe_ratio | -9.9560 |
| sortino_ratio | -4.1488 |
| max_drawdown | 0.9482 |
| cagr | -0.8821 |
| net_avg_win | 18.1325 |
| net_avg_loss | -41.1183 |
| avg_hold_time_bars | 13.6756 |
| exposure | 0.5505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
