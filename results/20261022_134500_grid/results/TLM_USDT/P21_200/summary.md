# EMA Hourly Continuation — TLM/USDT P21_200

**Symbol:** TLM/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 299 |
| net_profit_factor | 0.5104 |
| net_win_rate | 0.4080 |
| gross_profit_factor | 0.6889 |
| gross_win_rate | 0.4080 |
| sharpe_ratio | -4.8393 |
| sortino_ratio | -1.5913 |
| max_drawdown | 0.6515 |
| cagr | -0.5245 |
| net_avg_win | 54.8482 |
| net_avg_loss | -74.0663 |
| avg_hold_time_bars | 21.8261 |
| exposure | 0.5394 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
