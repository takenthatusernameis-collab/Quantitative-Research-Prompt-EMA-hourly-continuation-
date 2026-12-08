# EMA Hourly Continuation — LRC/USDT P20_55

**Symbol:** LRC/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 649 |
| net_profit_factor | 0.4149 |
| net_win_rate | 0.3713 |
| gross_profit_factor | 0.7711 |
| gross_win_rate | 0.3821 |
| sharpe_ratio | -11.3636 |
| sortino_ratio | -5.5336 |
| max_drawdown | 0.9784 |
| cagr | -0.9372 |
| net_avg_win | 28.7550 |
| net_avg_loss | -40.9418 |
| avg_hold_time_bars | 4.8629 |
| exposure | 0.2630 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
