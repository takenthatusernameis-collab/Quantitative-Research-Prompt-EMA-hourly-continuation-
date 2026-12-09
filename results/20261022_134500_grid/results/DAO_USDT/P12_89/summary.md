# EMA Hourly Continuation — DAO/USDT P12_89

**Symbol:** DAO/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.2511 |
| net_win_rate | 0.3071 |
| gross_profit_factor | 0.4533 |
| gross_win_rate | 0.3167 |
| sharpe_ratio | -12.8727 |
| sortino_ratio | -6.1678 |
| max_drawdown | 0.9854 |
| cagr | -0.9533 |
| net_avg_win | 17.2894 |
| net_avg_loss | -30.5147 |
| avg_hold_time_bars | 10.1785 |
| exposure | 0.5276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
