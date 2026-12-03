# EMA Hourly Continuation — ESE/USDT P12_34

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1083 |
| net_profit_factor | 0.4518 |
| net_win_rate | 0.4238 |
| gross_profit_factor | 0.8259 |
| gross_win_rate | 0.4358 |
| sharpe_ratio | -9.1808 |
| sortino_ratio | -4.1878 |
| max_drawdown | 0.9963 |
| cagr | -0.8899 |
| net_avg_win | 17.8853 |
| net_avg_loss | -29.1188 |
| avg_hold_time_bars | 6.3195 |
| exposure | 0.3111 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
