# EMA Hourly Continuation — ESE/USDT P26_50

**Symbol:** ESE/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 884 |
| net_profit_factor | 0.4126 |
| net_win_rate | 0.4197 |
| gross_profit_factor | 0.7734 |
| gross_win_rate | 0.4321 |
| sharpe_ratio | -8.3772 |
| sortino_ratio | -3.4980 |
| max_drawdown | 0.9892 |
| cagr | -0.8322 |
| net_avg_win | 18.7206 |
| net_avg_loss | -32.8115 |
| avg_hold_time_bars | 5.3654 |
| exposure | 0.2156 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
