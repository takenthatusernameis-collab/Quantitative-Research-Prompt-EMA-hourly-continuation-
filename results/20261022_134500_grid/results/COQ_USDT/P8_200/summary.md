# EMA Hourly Continuation — COQ/USDT P8_200

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.4955 |
| net_win_rate | 0.3907 |
| gross_profit_factor | 0.6548 |
| gross_win_rate | 0.3936 |
| sharpe_ratio | -5.5421 |
| sortino_ratio | -1.9462 |
| max_drawdown | 0.7272 |
| cagr | -0.6066 |
| net_avg_win | 52.8718 |
| net_avg_loss | -68.4156 |
| avg_hold_time_bars | 25.6239 |
| exposure | 0.7324 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
