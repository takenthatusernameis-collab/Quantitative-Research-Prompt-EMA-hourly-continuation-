# EMA Hourly Continuation — ADX/USDT P50_144

**Symbol:** ADX/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.5830 |
| net_win_rate | 0.5187 |
| gross_profit_factor | 1.2345 |
| gross_win_rate | 0.5436 |
| sharpe_ratio | -3.4785 |
| sortino_ratio | -1.0032 |
| max_drawdown | 0.5376 |
| cagr | -0.4110 |
| net_avg_win | 57.6854 |
| net_avg_loss | -106.6160 |
| avg_hold_time_bars | 11.7967 |
| exposure | 0.2369 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
