# EMA Hourly Continuation — TT/USDT P8_200

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 661 |
| net_profit_factor | 0.4460 |
| net_win_rate | 0.3646 |
| gross_profit_factor | 0.6842 |
| gross_win_rate | 0.3722 |
| sharpe_ratio | -7.0533 |
| sortino_ratio | -2.5290 |
| max_drawdown | 0.9543 |
| cagr | -0.7031 |
| net_avg_win | 31.8422 |
| net_avg_loss | -40.9685 |
| avg_hold_time_bars | 24.2723 |
| exposure | 0.7260 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
