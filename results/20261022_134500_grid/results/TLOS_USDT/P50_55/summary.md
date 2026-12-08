# EMA Hourly Continuation — TLOS/USDT P50_55

**Symbol:** TLOS/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.1877 |
| net_win_rate | 0.3194 |
| gross_profit_factor | 0.8554 |
| gross_win_rate | 0.4097 |
| sharpe_ratio | -11.5233 |
| sortino_ratio | -4.1256 |
| max_drawdown | 0.9623 |
| cagr | -0.9074 |
| net_avg_win | 24.1464 |
| net_avg_loss | -60.3954 |
| avg_hold_time_bars | 2.6389 |
| exposure | 0.0633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
