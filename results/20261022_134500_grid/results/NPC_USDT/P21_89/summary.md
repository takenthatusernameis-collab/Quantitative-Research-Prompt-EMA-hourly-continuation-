# EMA Hourly Continuation — NPC/USDT P21_89

**Symbol:** NPC/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.6826 |
| net_win_rate | 0.4821 |
| gross_profit_factor | 0.9379 |
| gross_win_rate | 0.4846 |
| sharpe_ratio | -3.2227 |
| sortino_ratio | -1.2141 |
| max_drawdown | 0.5798 |
| cagr | -0.4404 |
| net_avg_win | 62.7524 |
| net_avg_loss | -85.5575 |
| avg_hold_time_bars | 9.4667 |
| exposure | 0.3077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
