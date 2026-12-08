# EMA Hourly Continuation — VIRTUAL/USDT P12_20

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 835 |
| net_profit_factor | 0.2778 |
| net_win_rate | 0.4012 |
| gross_profit_factor | 0.6522 |
| gross_win_rate | 0.4216 |
| sharpe_ratio | -13.3990 |
| sortino_ratio | -7.4197 |
| max_drawdown | 0.9950 |
| cagr | -0.9782 |
| net_avg_win | 11.4267 |
| net_avg_loss | -27.5545 |
| avg_hold_time_bars | 2.1305 |
| exposure | 0.1470 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
