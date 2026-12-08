# EMA Hourly Continuation — GAS/USDT P20_144

**Symbol:** GAS/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.5761 |
| net_win_rate | 0.4699 |
| gross_profit_factor | 0.9134 |
| gross_win_rate | 0.4779 |
| sharpe_ratio | -3.6278 |
| sortino_ratio | -1.0838 |
| max_drawdown | 0.5246 |
| cagr | -0.4082 |
| net_avg_win | 59.5343 |
| net_avg_loss | -91.6013 |
| avg_hold_time_bars | 27.5020 |
| exposure | 0.5707 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
