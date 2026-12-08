# EMA Hourly Continuation — CHILLGUY/USDT P26_144

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.6854 |
| net_win_rate | 0.4697 |
| gross_profit_factor | 0.8837 |
| gross_win_rate | 0.4697 |
| sharpe_ratio | -2.6393 |
| sortino_ratio | -0.8233 |
| max_drawdown | 0.4321 |
| cagr | -0.3180 |
| net_avg_win | 71.6893 |
| net_avg_loss | -92.6412 |
| avg_hold_time_bars | 21.5568 |
| exposure | 0.4743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
