# EMA Hourly Continuation — TOKEN/USDT P34_50

**Symbol:** TOKEN/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3344 |
| net_win_rate | 0.3721 |
| gross_profit_factor | 0.7546 |
| gross_win_rate | 0.3992 |
| sharpe_ratio | -11.3939 |
| sortino_ratio | -5.0427 |
| max_drawdown | 0.9711 |
| cagr | -0.9247 |
| net_avg_win | 25.4052 |
| net_avg_loss | -45.0262 |
| avg_hold_time_bars | 3.0019 |
| exposure | 0.1291 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
