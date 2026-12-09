# EMA Hourly Continuation — NAVX/USDT P89_144

**Symbol:** NAVX/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 322 |
| net_profit_factor | 0.3635 |
| net_win_rate | 0.3851 |
| gross_profit_factor | 0.6770 |
| gross_win_rate | 0.4037 |
| sharpe_ratio | -7.3436 |
| sortino_ratio | -2.5303 |
| max_drawdown | 0.8260 |
| cagr | -0.7130 |
| net_avg_win | 37.7326 |
| net_avg_loss | -64.9996 |
| avg_hold_time_bars | 6.2547 |
| exposure | 0.1678 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
