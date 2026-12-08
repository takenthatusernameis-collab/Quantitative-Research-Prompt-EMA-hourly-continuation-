# EMA Hourly Continuation — F/USDT P34_200

**Symbol:** F/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 253 |
| net_profit_factor | 0.5405 |
| net_win_rate | 0.4387 |
| gross_profit_factor | 0.8272 |
| gross_win_rate | 0.4545 |
| sharpe_ratio | -3.9791 |
| sortino_ratio | -1.1945 |
| max_drawdown | 0.5480 |
| cagr | -0.4399 |
| net_avg_win | 58.0731 |
| net_avg_loss | -83.9855 |
| avg_hold_time_bars | 22.0870 |
| exposure | 0.4657 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
