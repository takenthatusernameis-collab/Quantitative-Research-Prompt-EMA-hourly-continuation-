# EMA Hourly Continuation — ZEUS/USDT P144_200

**Symbol:** ZEUS/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.4064 |
| net_win_rate | 0.3773 |
| gross_profit_factor | 0.6821 |
| gross_win_rate | 0.3834 |
| sharpe_ratio | -7.1932 |
| sortino_ratio | -2.4681 |
| max_drawdown | 0.8169 |
| cagr | -0.7104 |
| net_avg_win | 45.4708 |
| net_avg_loss | -67.7911 |
| avg_hold_time_bars | 5.0245 |
| exposure | 0.1365 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
