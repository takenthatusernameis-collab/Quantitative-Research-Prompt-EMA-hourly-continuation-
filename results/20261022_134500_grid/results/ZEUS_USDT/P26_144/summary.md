# EMA Hourly Continuation — ZEUS/USDT P26_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.5205 |
| net_win_rate | 0.3693 |
| gross_profit_factor | 0.7008 |
| gross_win_rate | 0.3715 |
| sharpe_ratio | -7.5113 |
| sortino_ratio | -3.0748 |
| max_drawdown | 0.8805 |
| cagr | -0.7684 |
| net_avg_win | 54.9158 |
| net_avg_loss | -61.7875 |
| avg_hold_time_bars | 11.7624 |
| exposure | 0.4538 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
