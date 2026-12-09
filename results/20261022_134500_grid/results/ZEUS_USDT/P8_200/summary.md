# EMA Hourly Continuation — ZEUS/USDT P8_200

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 247 |
| net_profit_factor | 0.5085 |
| net_win_rate | 0.3765 |
| gross_profit_factor | 0.6277 |
| gross_win_rate | 0.3765 |
| sharpe_ratio | -4.7135 |
| sortino_ratio | -1.4029 |
| max_drawdown | 0.5929 |
| cagr | -0.4804 |
| net_avg_win | 65.8626 |
| net_avg_loss | -78.2258 |
| avg_hold_time_bars | 39.9109 |
| exposure | 0.8215 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
