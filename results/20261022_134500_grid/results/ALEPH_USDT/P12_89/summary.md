# EMA Hourly Continuation — ALEPH/USDT P12_89

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.4434 |
| net_win_rate | 0.4240 |
| gross_profit_factor | 0.7325 |
| gross_win_rate | 0.4387 |
| sharpe_ratio | -6.4029 |
| sortino_ratio | -2.4299 |
| max_drawdown | 0.8138 |
| cagr | -0.7013 |
| net_avg_win | 37.2505 |
| net_avg_loss | -61.8449 |
| avg_hold_time_bars | 11.7770 |
| exposure | 0.4004 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
