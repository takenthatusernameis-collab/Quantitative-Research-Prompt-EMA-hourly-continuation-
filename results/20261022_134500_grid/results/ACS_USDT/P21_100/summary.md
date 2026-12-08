# EMA Hourly Continuation — ACS/USDT P21_100

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 511 |
| net_profit_factor | 0.3177 |
| net_win_rate | 0.3444 |
| gross_profit_factor | 0.5038 |
| gross_win_rate | 0.3542 |
| sharpe_ratio | -10.1326 |
| sortino_ratio | -4.3270 |
| max_drawdown | 0.9487 |
| cagr | -0.8836 |
| net_avg_win | 25.1036 |
| net_avg_loss | -41.5084 |
| avg_hold_time_bars | 10.3601 |
| exposure | 0.4376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
