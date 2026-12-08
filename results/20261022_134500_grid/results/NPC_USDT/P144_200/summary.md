# EMA Hourly Continuation — NPC/USDT P144_200

**Symbol:** NPC/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 215 |
| net_profit_factor | 0.5792 |
| net_win_rate | 0.4884 |
| gross_profit_factor | 0.9443 |
| gross_win_rate | 0.4977 |
| sharpe_ratio | -3.0659 |
| sortino_ratio | -0.8539 |
| max_drawdown | 0.4651 |
| cagr | -0.3410 |
| net_avg_win | 57.0569 |
| net_avg_loss | -94.0248 |
| avg_hold_time_bars | 4.5116 |
| exposure | 0.0808 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
