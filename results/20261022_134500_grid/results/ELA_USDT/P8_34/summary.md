# EMA Hourly Continuation — ELA/USDT P8_34

**Symbol:** ELA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 833 |
| net_profit_factor | 0.3870 |
| net_win_rate | 0.3709 |
| gross_profit_factor | 0.7215 |
| gross_win_rate | 0.3938 |
| sharpe_ratio | -12.3520 |
| sortino_ratio | -6.8033 |
| max_drawdown | 0.9904 |
| cagr | -0.9654 |
| net_avg_win | 20.2301 |
| net_avg_loss | -30.8231 |
| avg_hold_time_bars | 4.9472 |
| exposure | 0.3434 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
