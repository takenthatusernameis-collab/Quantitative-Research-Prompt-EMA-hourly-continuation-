# EMA Hourly Continuation — NAVX/USDT P12_21

**Symbol:** NAVX/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 791 |
| net_profit_factor | 0.3318 |
| net_win_rate | 0.3249 |
| gross_profit_factor | 0.6948 |
| gross_win_rate | 0.3540 |
| sharpe_ratio | -15.1952 |
| sortino_ratio | -8.2998 |
| max_drawdown | 0.9967 |
| cagr | -0.9845 |
| net_avg_win | 19.2603 |
| net_avg_loss | -27.9341 |
| avg_hold_time_bars | 3.3224 |
| exposure | 0.2190 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
