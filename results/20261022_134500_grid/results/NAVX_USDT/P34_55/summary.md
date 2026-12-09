# EMA Hourly Continuation — NAVX/USDT P34_55

**Symbol:** NAVX/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 509 |
| net_profit_factor | 0.2814 |
| net_win_rate | 0.3556 |
| gross_profit_factor | 0.5391 |
| gross_win_rate | 0.3733 |
| sharpe_ratio | -10.5430 |
| sortino_ratio | -4.6187 |
| max_drawdown | 0.9560 |
| cagr | -0.8946 |
| net_avg_win | 20.6466 |
| net_avg_loss | -40.4827 |
| avg_hold_time_bars | 3.9077 |
| exposure | 0.1658 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
