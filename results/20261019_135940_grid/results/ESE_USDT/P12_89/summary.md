# EMA Hourly Continuation — ESE/USDT P12_89

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 688 |
| net_profit_factor | 0.5609 |
| net_win_rate | 0.4695 |
| gross_profit_factor | 0.8573 |
| gross_win_rate | 0.4738 |
| sharpe_ratio | -4.4039 |
| sortino_ratio | -1.6094 |
| max_drawdown | 0.8757 |
| cagr | -0.5469 |
| net_avg_win | 34.1308 |
| net_avg_loss | -53.8487 |
| avg_hold_time_bars | 17.5480 |
| exposure | 0.5488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
