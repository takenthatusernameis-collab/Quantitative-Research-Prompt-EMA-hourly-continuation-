# EMA Hourly Continuation — TLM/USDT P8_200

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 319 |
| net_profit_factor | 0.4973 |
| net_win_rate | 0.4075 |
| gross_profit_factor | 0.7386 |
| gross_win_rate | 0.4169 |
| sharpe_ratio | -5.3414 |
| sortino_ratio | -1.7945 |
| max_drawdown | 0.7071 |
| cagr | -0.5799 |
| net_avg_win | 53.1204 |
| net_avg_loss | -73.4742 |
| avg_hold_time_bars | 27.1129 |
| exposure | 0.7149 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
