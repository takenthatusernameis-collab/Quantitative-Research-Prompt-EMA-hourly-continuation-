# EMA Hourly Continuation — MAV/USDT P55_144

**Symbol:** MAV/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.5879 |
| net_win_rate | 0.4488 |
| gross_profit_factor | 0.8460 |
| gross_win_rate | 0.4528 |
| sharpe_ratio | -3.6543 |
| sortino_ratio | -1.1090 |
| max_drawdown | 0.5160 |
| cagr | -0.4068 |
| net_avg_win | 64.3055 |
| net_avg_loss | -89.0639 |
| avg_hold_time_bars | 14.6693 |
| exposure | 0.3080 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
