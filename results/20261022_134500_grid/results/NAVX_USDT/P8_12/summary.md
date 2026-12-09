# EMA Hourly Continuation — NAVX/USDT P8_12

**Symbol:** NAVX/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 958 |
| net_profit_factor | 0.2586 |
| net_win_rate | 0.2881 |
| gross_profit_factor | 0.6263 |
| gross_win_rate | 0.3309 |
| sharpe_ratio | -19.4782 |
| sortino_ratio | -11.7902 |
| max_drawdown | 0.9998 |
| cagr | -0.9979 |
| net_avg_win | 12.6326 |
| net_avg_loss | -19.7720 |
| avg_hold_time_bars | 2.6848 |
| exposure | 0.2143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
