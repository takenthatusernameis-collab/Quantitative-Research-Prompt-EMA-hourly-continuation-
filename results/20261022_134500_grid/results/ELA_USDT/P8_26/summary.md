# EMA Hourly Continuation — ELA/USDT P8_26

**Symbol:** ELA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 865 |
| net_profit_factor | 0.3503 |
| net_win_rate | 0.3630 |
| gross_profit_factor | 0.6513 |
| gross_win_rate | 0.3873 |
| sharpe_ratio | -13.4249 |
| sortino_ratio | -7.5793 |
| max_drawdown | 0.9944 |
| cagr | -0.9767 |
| net_avg_win | 17.0678 |
| net_avg_loss | -27.7698 |
| avg_hold_time_bars | 4.3908 |
| exposure | 0.3165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
