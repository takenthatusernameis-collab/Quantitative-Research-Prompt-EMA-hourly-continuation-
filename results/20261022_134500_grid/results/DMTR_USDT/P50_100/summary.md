# EMA Hourly Continuation — DMTR/USDT P50_100

**Symbol:** DMTR/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.4456 |
| net_win_rate | 0.4226 |
| gross_profit_factor | 0.7702 |
| gross_win_rate | 0.4377 |
| sharpe_ratio | -5.3145 |
| sortino_ratio | -1.6487 |
| max_drawdown | 0.6864 |
| cagr | -0.5543 |
| net_avg_win | 48.0412 |
| net_avg_loss | -78.9220 |
| avg_hold_time_bars | 7.1887 |
| exposure | 0.1588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
