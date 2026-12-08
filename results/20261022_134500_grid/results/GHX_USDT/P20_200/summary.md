# EMA Hourly Continuation — GHX/USDT P20_200

**Symbol:** GHX/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.2829 |
| net_win_rate | 0.3557 |
| gross_profit_factor | 0.4851 |
| gross_win_rate | 0.3691 |
| sharpe_ratio | -7.0718 |
| sortino_ratio | -2.3059 |
| max_drawdown | 0.8060 |
| cagr | -0.6853 |
| net_avg_win | 29.5727 |
| net_avg_loss | -57.7203 |
| avg_hold_time_bars | 21.9430 |
| exposure | 0.5449 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
