# EMA Hourly Continuation — ALEPH/USDT P12_144

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.5306 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.7890 |
| gross_win_rate | 0.4586 |
| sharpe_ratio | -4.3239 |
| sortino_ratio | -1.4999 |
| max_drawdown | 0.6667 |
| cagr | -0.5148 |
| net_avg_win | 47.0554 |
| net_avg_loss | -71.6135 |
| avg_hold_time_bars | 17.4231 |
| exposure | 0.4908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
