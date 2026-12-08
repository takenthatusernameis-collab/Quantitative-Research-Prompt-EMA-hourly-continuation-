# EMA Hourly Continuation — TLM/USDT P34_50

**Symbol:** TLM/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 497 |
| net_profit_factor | 0.3048 |
| net_win_rate | 0.3682 |
| gross_profit_factor | 0.7406 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -10.4848 |
| sortino_ratio | -4.5309 |
| max_drawdown | 0.9575 |
| cagr | -0.8936 |
| net_avg_win | 22.8684 |
| net_avg_loss | -43.7312 |
| avg_hold_time_bars | 2.9718 |
| exposure | 0.1221 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
