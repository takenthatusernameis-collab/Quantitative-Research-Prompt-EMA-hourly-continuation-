# EMA Hourly Continuation — GIGA/USDT P12_34

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 737 |
| net_profit_factor | 0.5356 |
| net_win_rate | 0.4125 |
| gross_profit_factor | 0.8515 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -8.9284 |
| sortino_ratio | -4.6313 |
| max_drawdown | 0.9543 |
| cagr | -0.8893 |
| net_avg_win | 36.1174 |
| net_avg_loss | -47.3462 |
| avg_hold_time_bars | 4.3718 |
| exposure | 0.2663 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
