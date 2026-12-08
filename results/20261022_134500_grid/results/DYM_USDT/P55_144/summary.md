# EMA Hourly Continuation — DYM/USDT P55_144

**Symbol:** DYM/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 247 |
| net_profit_factor | 0.7822 |
| net_win_rate | 0.5182 |
| gross_profit_factor | 1.1343 |
| gross_win_rate | 0.5263 |
| sharpe_ratio | -1.7956 |
| sortino_ratio | -0.5442 |
| max_drawdown | 0.4256 |
| cagr | -0.2270 |
| net_avg_win | 83.3825 |
| net_avg_loss | -114.6663 |
| avg_hold_time_bars | 13.1174 |
| exposure | 0.2700 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
