# EMA Hourly Continuation — TLM/USDT P50_144

**Symbol:** TLM/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.4318 |
| net_win_rate | 0.4065 |
| gross_profit_factor | 0.7049 |
| gross_win_rate | 0.4129 |
| sharpe_ratio | -6.0193 |
| sortino_ratio | -2.0091 |
| max_drawdown | 0.7444 |
| cagr | -0.6231 |
| net_avg_win | 44.6380 |
| net_avg_loss | -70.7937 |
| avg_hold_time_bars | 10.0935 |
| exposure | 0.2586 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
