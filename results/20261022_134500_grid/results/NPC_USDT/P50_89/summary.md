# EMA Hourly Continuation — NPC/USDT P50_89

**Symbol:** NPC/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 324 |
| net_profit_factor | 0.7033 |
| net_win_rate | 0.5154 |
| gross_profit_factor | 1.0647 |
| gross_win_rate | 0.5185 |
| sharpe_ratio | -2.6806 |
| sortino_ratio | -0.9326 |
| max_drawdown | 0.4648 |
| cagr | -0.3548 |
| net_avg_win | 64.0566 |
| net_avg_loss | -96.8814 |
| avg_hold_time_bars | 4.7315 |
| exposure | 0.1278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
