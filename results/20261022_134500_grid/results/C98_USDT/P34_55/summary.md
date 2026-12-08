# EMA Hourly Continuation — C98/USDT P34_55

**Symbol:** C98/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 478 |
| net_profit_factor | 0.4204 |
| net_win_rate | 0.4372 |
| gross_profit_factor | 0.8449 |
| gross_win_rate | 0.4603 |
| sharpe_ratio | -7.8456 |
| sortino_ratio | -3.3087 |
| max_drawdown | 0.8946 |
| cagr | -0.8010 |
| net_avg_win | 30.9080 |
| net_avg_loss | -57.1164 |
| avg_hold_time_bars | 4.2197 |
| exposure | 0.1681 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
