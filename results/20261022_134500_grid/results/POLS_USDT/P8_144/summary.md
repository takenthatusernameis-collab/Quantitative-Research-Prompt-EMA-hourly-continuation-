# EMA Hourly Continuation — POLS/USDT P8_144

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 438 |
| net_profit_factor | 0.3594 |
| net_win_rate | 0.3493 |
| gross_profit_factor | 0.5402 |
| gross_win_rate | 0.3516 |
| sharpe_ratio | -8.5529 |
| sortino_ratio | -3.4137 |
| max_drawdown | 0.9003 |
| cagr | -0.8071 |
| net_avg_win | 32.8158 |
| net_avg_loss | -49.0211 |
| avg_hold_time_bars | 18.9087 |
| exposure | 0.6902 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
