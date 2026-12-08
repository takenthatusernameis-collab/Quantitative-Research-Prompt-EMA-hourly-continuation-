# EMA Hourly Continuation — ORDER/USDT P8_144

**Symbol:** ORDER/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.5280 |
| net_win_rate | 0.4340 |
| gross_profit_factor | 0.7551 |
| gross_win_rate | 0.4410 |
| sharpe_ratio | -4.1939 |
| sortino_ratio | -1.3515 |
| max_drawdown | 0.5916 |
| cagr | -0.4746 |
| net_avg_win | 52.4219 |
| net_avg_loss | -76.1437 |
| avg_hold_time_bars | 30.2708 |
| exposure | 0.7265 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
