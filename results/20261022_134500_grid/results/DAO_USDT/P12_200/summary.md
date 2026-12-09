# EMA Hourly Continuation — DAO/USDT P12_200

**Symbol:** DAO/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.2800 |
| net_win_rate | 0.3324 |
| gross_profit_factor | 0.4308 |
| gross_win_rate | 0.3405 |
| sharpe_ratio | -8.3057 |
| sortino_ratio | -3.0708 |
| max_drawdown | 0.8697 |
| cagr | -0.7716 |
| net_avg_win | 27.2060 |
| net_avg_loss | -48.3949 |
| avg_hold_time_bars | 21.9383 |
| exposure | 0.6819 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
