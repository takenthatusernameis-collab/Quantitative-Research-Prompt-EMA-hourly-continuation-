# EMA Hourly Continuation — MAPO/USDT P20_89

**Symbol:** MAPO/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.3143 |
| net_win_rate | 0.3626 |
| gross_profit_factor | 0.7137 |
| gross_win_rate | 0.3796 |
| sharpe_ratio | -9.1938 |
| sortino_ratio | -3.3082 |
| max_drawdown | 0.9098 |
| cagr | -0.8228 |
| net_avg_win | 32.4559 |
| net_avg_loss | -58.7546 |
| avg_hold_time_bars | 13.2238 |
| exposure | 0.3890 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
