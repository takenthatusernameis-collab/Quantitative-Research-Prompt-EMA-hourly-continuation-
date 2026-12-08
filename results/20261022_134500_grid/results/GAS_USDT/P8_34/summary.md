# EMA Hourly Continuation — GAS/USDT P8_34

**Symbol:** GAS/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 716 |
| net_profit_factor | 0.3677 |
| net_win_rate | 0.3980 |
| gross_profit_factor | 0.7556 |
| gross_win_rate | 0.4246 |
| sharpe_ratio | -11.3506 |
| sortino_ratio | -5.8304 |
| max_drawdown | 0.9817 |
| cagr | -0.9453 |
| net_avg_win | 20.0243 |
| net_avg_loss | -36.0093 |
| avg_hold_time_bars | 6.4246 |
| exposure | 0.3833 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
