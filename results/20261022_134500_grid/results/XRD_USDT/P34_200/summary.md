# EMA Hourly Continuation — XRD/USDT P34_200

**Symbol:** XRD/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 192 |
| net_profit_factor | 0.6296 |
| net_win_rate | 0.4479 |
| gross_profit_factor | 0.8181 |
| gross_win_rate | 0.4531 |
| sharpe_ratio | -2.6087 |
| sortino_ratio | -0.6886 |
| max_drawdown | 0.4335 |
| cagr | -0.2788 |
| net_avg_win | 71.3339 |
| net_avg_loss | -91.9245 |
| avg_hold_time_bars | 30.9896 |
| exposure | 0.4958 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
