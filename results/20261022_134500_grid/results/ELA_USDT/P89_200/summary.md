# EMA Hourly Continuation — ELA/USDT P89_200

**Symbol:** ELA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.5271 |
| net_win_rate | 0.4400 |
| gross_profit_factor | 0.8066 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -4.4611 |
| sortino_ratio | -1.4188 |
| max_drawdown | 0.6099 |
| cagr | -0.4890 |
| net_avg_win | 55.3865 |
| net_avg_loss | -82.5671 |
| avg_hold_time_bars | 12.8036 |
| exposure | 0.2934 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
