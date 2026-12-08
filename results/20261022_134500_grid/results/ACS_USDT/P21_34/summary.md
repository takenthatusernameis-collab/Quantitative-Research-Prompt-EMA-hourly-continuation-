# EMA Hourly Continuation — ACS/USDT P21_34

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 746 |
| net_profit_factor | 0.1961 |
| net_win_rate | 0.2922 |
| gross_profit_factor | 0.5311 |
| gross_win_rate | 0.3378 |
| sharpe_ratio | -16.8587 |
| sortino_ratio | -8.9887 |
| max_drawdown | 0.9985 |
| cagr | -0.9906 |
| net_avg_win | 11.1753 |
| net_avg_loss | -23.5235 |
| avg_hold_time_bars | 3.6461 |
| exposure | 0.2248 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
