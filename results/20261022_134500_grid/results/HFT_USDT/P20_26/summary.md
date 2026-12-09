# EMA Hourly Continuation — HFT/USDT P20_26

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 746 |
| net_profit_factor | 0.2358 |
| net_win_rate | 0.3338 |
| gross_profit_factor | 0.6015 |
| gross_win_rate | 0.3673 |
| sharpe_ratio | -15.2259 |
| sortino_ratio | -8.0867 |
| max_drawdown | 0.9967 |
| cagr | -0.9841 |
| net_avg_win | 12.3533 |
| net_avg_loss | -26.2437 |
| avg_hold_time_bars | 2.1099 |
| exposure | 0.1301 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
