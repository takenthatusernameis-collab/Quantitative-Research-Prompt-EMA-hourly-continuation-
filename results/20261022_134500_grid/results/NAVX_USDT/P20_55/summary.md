# EMA Hourly Continuation — NAVX/USDT P20_55

**Symbol:** NAVX/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 513 |
| net_profit_factor | 0.3928 |
| net_win_rate | 0.3899 |
| gross_profit_factor | 0.6672 |
| gross_win_rate | 0.4035 |
| sharpe_ratio | -8.7181 |
| sortino_ratio | -3.7593 |
| max_drawdown | 0.9267 |
| cagr | -0.8446 |
| net_avg_win | 29.8231 |
| net_avg_loss | -48.5110 |
| avg_hold_time_bars | 6.5146 |
| exposure | 0.2785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
