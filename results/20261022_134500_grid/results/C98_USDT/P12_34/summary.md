# EMA Hourly Continuation — C98/USDT P12_34

**Symbol:** C98/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 650 |
| net_profit_factor | 0.4587 |
| net_win_rate | 0.4292 |
| gross_profit_factor | 0.8626 |
| gross_win_rate | 0.4662 |
| sharpe_ratio | -8.6768 |
| sortino_ratio | -4.2130 |
| max_drawdown | 0.9442 |
| cagr | -0.8747 |
| net_avg_win | 28.6122 |
| net_avg_loss | -46.9050 |
| avg_hold_time_bars | 5.2877 |
| exposure | 0.2864 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
