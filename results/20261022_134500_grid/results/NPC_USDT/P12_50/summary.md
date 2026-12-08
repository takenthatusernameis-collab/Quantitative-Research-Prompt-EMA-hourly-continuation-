# EMA Hourly Continuation — NPC/USDT P12_50

**Symbol:** NPC/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.6916 |
| net_win_rate | 0.4875 |
| gross_profit_factor | 0.9849 |
| gross_win_rate | 0.4892 |
| sharpe_ratio | -4.0129 |
| sortino_ratio | -1.8205 |
| max_drawdown | 0.7016 |
| cagr | -0.5775 |
| net_avg_win | 57.1108 |
| net_avg_loss | -78.5372 |
| avg_hold_time_bars | 6.7258 |
| exposure | 0.3127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
