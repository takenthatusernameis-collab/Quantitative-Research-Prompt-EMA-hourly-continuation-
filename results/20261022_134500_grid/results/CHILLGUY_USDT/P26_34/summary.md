# EMA Hourly Continuation — CHILLGUY/USDT P26_34

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.3257 |
| net_win_rate | 0.3810 |
| gross_profit_factor | 0.6989 |
| gross_win_rate | 0.4172 |
| sharpe_ratio | -11.0926 |
| sortino_ratio | -5.1342 |
| max_drawdown | 0.9733 |
| cagr | -0.9282 |
| net_avg_win | 21.2601 |
| net_avg_loss | -40.1881 |
| avg_hold_time_bars | 2.4828 |
| exposure | 0.1200 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
