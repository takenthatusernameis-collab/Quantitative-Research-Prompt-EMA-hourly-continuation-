# EMA Hourly Continuation — SD/USDT P20_89

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.4625 |
| net_win_rate | 0.4097 |
| gross_profit_factor | 0.7098 |
| gross_win_rate | 0.4198 |
| sharpe_ratio | -6.1096 |
| sortino_ratio | -2.2890 |
| max_drawdown | 0.7906 |
| cagr | -0.6669 |
| net_avg_win | 41.7369 |
| net_avg_loss | -62.6193 |
| avg_hold_time_bars | 11.2646 |
| exposure | 0.3660 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
