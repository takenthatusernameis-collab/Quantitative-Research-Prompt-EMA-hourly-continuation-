# EMA Hourly Continuation — POND/USDT P21_144

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 329 |
| net_profit_factor | 0.4679 |
| net_win_rate | 0.3951 |
| gross_profit_factor | 0.6842 |
| gross_win_rate | 0.3982 |
| sharpe_ratio | -5.6184 |
| sortino_ratio | -1.9422 |
| max_drawdown | 0.7213 |
| cagr | -0.5996 |
| net_avg_win | 48.3294 |
| net_avg_loss | -67.4775 |
| avg_hold_time_bars | 21.1003 |
| exposure | 0.5785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
