# EMA Hourly Continuation — BAN/USDT P8_26

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 808 |
| net_profit_factor | 0.4193 |
| net_win_rate | 0.4035 |
| gross_profit_factor | 0.8193 |
| gross_win_rate | 0.4431 |
| sharpe_ratio | -11.3337 |
| sortino_ratio | -6.1611 |
| max_drawdown | 0.9851 |
| cagr | -0.9531 |
| net_avg_win | 21.8135 |
| net_avg_loss | -35.1868 |
| avg_hold_time_bars | 4.3205 |
| exposure | 0.2909 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
