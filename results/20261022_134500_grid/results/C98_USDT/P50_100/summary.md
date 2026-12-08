# EMA Hourly Continuation — C98/USDT P50_100

**Symbol:** C98/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.5543 |
| net_win_rate | 0.4735 |
| gross_profit_factor | 0.9318 |
| gross_win_rate | 0.4891 |
| sharpe_ratio | -4.1095 |
| sortino_ratio | -1.4183 |
| max_drawdown | 0.6017 |
| cagr | -0.4831 |
| net_avg_win | 48.6907 |
| net_avg_loss | -79.0030 |
| avg_hold_time_bars | 9.4081 |
| exposure | 0.2517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
