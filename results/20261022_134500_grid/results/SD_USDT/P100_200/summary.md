# EMA Hourly Continuation — SD/USDT P100_200

**Symbol:** SD/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 229 |
| net_profit_factor | 0.4420 |
| net_win_rate | 0.4105 |
| gross_profit_factor | 0.7036 |
| gross_win_rate | 0.4148 |
| sharpe_ratio | -4.8945 |
| sortino_ratio | -1.3902 |
| max_drawdown | 0.6385 |
| cagr | -0.4956 |
| net_avg_win | 51.5147 |
| net_avg_loss | -81.1532 |
| avg_hold_time_bars | 10.8646 |
| exposure | 0.2057 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
