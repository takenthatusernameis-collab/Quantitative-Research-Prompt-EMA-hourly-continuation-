# EMA Hourly Continuation — COQ/USDT P12_55

**Symbol:** COQ/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 646 |
| net_profit_factor | 0.5187 |
| net_win_rate | 0.3684 |
| gross_profit_factor | 0.7806 |
| gross_win_rate | 0.3746 |
| sharpe_ratio | -9.4963 |
| sortino_ratio | -4.6065 |
| max_drawdown | 0.9537 |
| cagr | -0.8906 |
| net_avg_win | 43.0977 |
| net_avg_loss | -48.4672 |
| avg_hold_time_bars | 7.3777 |
| exposure | 0.3972 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
