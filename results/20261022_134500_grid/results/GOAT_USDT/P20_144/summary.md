# EMA Hourly Continuation — GOAT/USDT P20_144

**Symbol:** GOAT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 252 |
| net_profit_factor | 0.5235 |
| net_win_rate | 0.4325 |
| gross_profit_factor | 0.7591 |
| gross_win_rate | 0.4365 |
| sharpe_ratio | -4.2631 |
| sortino_ratio | -1.2816 |
| max_drawdown | 0.6077 |
| cagr | -0.4595 |
| net_avg_win | 57.7102 |
| net_avg_loss | -84.0218 |
| avg_hold_time_bars | 29.0079 |
| exposure | 0.6042 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
