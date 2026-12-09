# EMA Hourly Continuation — DENT/USDT P34_50

**Symbol:** DENT/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 711 |
| net_profit_factor | 0.3143 |
| net_win_rate | 0.3193 |
| gross_profit_factor | 0.6698 |
| gross_win_rate | 0.3376 |
| sharpe_ratio | -14.0865 |
| sortino_ratio | -7.2539 |
| max_drawdown | 0.9930 |
| cagr | -0.9729 |
| net_avg_win | 20.0490 |
| net_avg_loss | -29.9168 |
| avg_hold_time_bars | 2.8678 |
| exposure | 0.1699 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
