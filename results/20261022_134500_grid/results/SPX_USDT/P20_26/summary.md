# EMA Hourly Continuation — SPX/USDT P20_26

**Symbol:** SPX/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 708 |
| net_profit_factor | 0.3022 |
| net_win_rate | 0.3588 |
| gross_profit_factor | 0.6119 |
| gross_win_rate | 0.3912 |
| sharpe_ratio | -13.5596 |
| sortino_ratio | -6.9705 |
| max_drawdown | 0.9931 |
| cagr | -0.9726 |
| net_avg_win | 16.9352 |
| net_avg_loss | -31.3477 |
| avg_hold_time_bars | 1.9619 |
| exposure | 0.1148 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
