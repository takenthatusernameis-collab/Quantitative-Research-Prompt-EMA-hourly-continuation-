# EMA Hourly Continuation — BANANA/USDT P8_144

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 253 |
| net_profit_factor | 0.6295 |
| net_win_rate | 0.4901 |
| gross_profit_factor | 0.9938 |
| gross_win_rate | 0.5059 |
| sharpe_ratio | -2.9806 |
| sortino_ratio | -0.8900 |
| max_drawdown | 0.4961 |
| cagr | -0.3586 |
| net_avg_win | 62.7946 |
| net_avg_loss | -95.8940 |
| avg_hold_time_bars | 36.1976 |
| exposure | 0.7570 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
