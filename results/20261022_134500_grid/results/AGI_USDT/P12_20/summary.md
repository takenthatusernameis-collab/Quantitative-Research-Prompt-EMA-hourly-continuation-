# EMA Hourly Continuation — AGI/USDT P12_20

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.3207 |
| net_win_rate | 0.4333 |
| gross_profit_factor | 0.9179 |
| gross_win_rate | 0.4667 |
| sharpe_ratio | -10.0913 |
| sortino_ratio | -4.8556 |
| max_drawdown | 0.9651 |
| cagr | -0.9137 |
| net_avg_win | 16.6894 |
| net_avg_loss | -39.7965 |
| avg_hold_time_bars | 4.3270 |
| exposure | 0.2272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
