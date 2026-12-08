# EMA Hourly Continuation — ORDER/USDT P21_55

**Symbol:** ORDER/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 465 |
| net_profit_factor | 0.5280 |
| net_win_rate | 0.4538 |
| gross_profit_factor | 0.8808 |
| gross_win_rate | 0.4710 |
| sharpe_ratio | -5.9543 |
| sortino_ratio | -2.4638 |
| max_drawdown | 0.8056 |
| cagr | -0.6906 |
| net_avg_win | 42.3774 |
| net_avg_loss | -66.6787 |
| avg_hold_time_bars | 6.6043 |
| exposure | 0.2559 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
