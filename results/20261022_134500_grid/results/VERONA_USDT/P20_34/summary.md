# EMA Hourly Continuation — VERONA/USDT P20_34

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.3269 |
| net_win_rate | 0.3808 |
| gross_profit_factor | 0.7088 |
| gross_win_rate | 0.4143 |
| sharpe_ratio | -9.8440 |
| sortino_ratio | -4.0453 |
| max_drawdown | 0.9399 |
| cagr | -0.8680 |
| net_avg_win | 26.6261 |
| net_avg_loss | -50.1045 |
| avg_hold_time_bars | 4.2160 |
| exposure | 0.1578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
