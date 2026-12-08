# EMA Hourly Continuation — C98/USDT P89_144

**Symbol:** C98/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.5914 |
| net_win_rate | 0.5018 |
| gross_profit_factor | 1.0261 |
| gross_win_rate | 0.5162 |
| sharpe_ratio | -3.3268 |
| sortino_ratio | -1.0555 |
| max_drawdown | 0.5099 |
| cagr | -0.3977 |
| net_avg_win | 52.1229 |
| net_avg_loss | -88.7791 |
| avg_hold_time_bars | 5.5271 |
| exposure | 0.1276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
