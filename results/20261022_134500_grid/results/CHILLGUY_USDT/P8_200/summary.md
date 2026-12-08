# EMA Hourly Continuation — CHILLGUY/USDT P8_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 169 |
| net_profit_factor | 0.7014 |
| net_win_rate | 0.4675 |
| gross_profit_factor | 0.8688 |
| gross_win_rate | 0.4675 |
| sharpe_ratio | -1.9659 |
| sortino_ratio | -0.4846 |
| max_drawdown | 0.2937 |
| cagr | -0.2059 |
| net_avg_win | 80.5098 |
| net_avg_loss | -100.7528 |
| avg_hold_time_bars | 57.3491 |
| exposure | 0.8077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
