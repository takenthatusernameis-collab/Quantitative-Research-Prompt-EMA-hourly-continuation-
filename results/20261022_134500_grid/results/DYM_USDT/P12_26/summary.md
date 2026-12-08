# EMA Hourly Continuation — DYM/USDT P12_26

**Symbol:** DYM/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.3947 |
| net_win_rate | 0.4526 |
| gross_profit_factor | 0.7870 |
| gross_win_rate | 0.4767 |
| sharpe_ratio | -8.5780 |
| sortino_ratio | -4.2055 |
| max_drawdown | 0.9447 |
| cagr | -0.8761 |
| net_avg_win | 20.4227 |
| net_avg_loss | -42.7884 |
| avg_hold_time_bars | 4.1368 |
| exposure | 0.2293 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
