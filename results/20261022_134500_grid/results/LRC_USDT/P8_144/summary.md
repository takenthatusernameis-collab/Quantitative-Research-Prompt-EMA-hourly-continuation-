# EMA Hourly Continuation — LRC/USDT P8_144

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.4279 |
| net_win_rate | 0.3711 |
| gross_profit_factor | 0.6284 |
| gross_win_rate | 0.3866 |
| sharpe_ratio | -7.1998 |
| sortino_ratio | -2.6916 |
| max_drawdown | 0.8349 |
| cagr | -0.7309 |
| net_avg_win | 43.3458 |
| net_avg_loss | -59.7781 |
| avg_hold_time_bars | 21.2113 |
| exposure | 0.6858 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
