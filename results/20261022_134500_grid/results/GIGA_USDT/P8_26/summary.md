# EMA Hourly Continuation — GIGA/USDT P8_26

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 841 |
| net_profit_factor | 0.5456 |
| net_win_rate | 0.4162 |
| gross_profit_factor | 0.8967 |
| gross_win_rate | 0.4281 |
| sharpe_ratio | -9.7038 |
| sortino_ratio | -5.3721 |
| max_drawdown | 0.9732 |
| cagr | -0.9238 |
| net_avg_win | 33.3264 |
| net_avg_loss | -43.5403 |
| avg_hold_time_bars | 4.3734 |
| exposure | 0.3040 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
