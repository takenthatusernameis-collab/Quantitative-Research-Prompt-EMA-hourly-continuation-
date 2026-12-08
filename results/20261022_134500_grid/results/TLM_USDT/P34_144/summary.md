# EMA Hourly Continuation — TLM/USDT P34_144

**Symbol:** TLM/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 324 |
| net_profit_factor | 0.4855 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7519 |
| gross_win_rate | 0.4290 |
| sharpe_ratio | -5.3753 |
| sortino_ratio | -1.8295 |
| max_drawdown | 0.7137 |
| cagr | -0.5852 |
| net_avg_win | 48.8111 |
| net_avg_loss | -72.7241 |
| avg_hold_time_bars | 12.4167 |
| exposure | 0.3325 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
