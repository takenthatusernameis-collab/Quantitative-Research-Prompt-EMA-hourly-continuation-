# EMA Hourly Continuation — CHILLGUY/USDT P26_89

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.5615 |
| net_win_rate | 0.4514 |
| gross_profit_factor | 0.8254 |
| gross_win_rate | 0.4589 |
| sharpe_ratio | -4.6643 |
| sortino_ratio | -1.7788 |
| max_drawdown | 0.6951 |
| cagr | -0.5701 |
| net_avg_win | 48.4870 |
| net_avg_loss | -71.0449 |
| avg_hold_time_bars | 9.2219 |
| exposure | 0.3082 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
