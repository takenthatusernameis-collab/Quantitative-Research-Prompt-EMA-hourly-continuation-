# EMA Hourly Continuation — SYRUP/USDT P12_26

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 758 |
| net_profit_factor | 0.4447 |
| net_win_rate | 0.4420 |
| gross_profit_factor | 0.8674 |
| gross_win_rate | 0.4565 |
| sharpe_ratio | -9.7192 |
| sortino_ratio | -5.1093 |
| max_drawdown | 0.9704 |
| cagr | -0.9187 |
| net_avg_win | 23.1566 |
| net_avg_loss | -41.2410 |
| avg_hold_time_bars | 3.5290 |
| exposure | 0.2211 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
