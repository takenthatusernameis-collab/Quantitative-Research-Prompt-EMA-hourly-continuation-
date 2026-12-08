# EMA Hourly Continuation — LRC/USDT P21_100

**Symbol:** LRC/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.4666 |
| net_win_rate | 0.4142 |
| gross_profit_factor | 0.7588 |
| gross_win_rate | 0.4221 |
| sharpe_ratio | -7.3294 |
| sortino_ratio | -3.1373 |
| max_drawdown | 0.8757 |
| cagr | -0.7803 |
| net_avg_win | 36.4338 |
| net_avg_loss | -55.2066 |
| avg_hold_time_bars | 9.3353 |
| exposure | 0.3944 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
