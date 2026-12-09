# EMA Hourly Continuation — SCR/USDT P21_144

**Symbol:** SCR/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.6905 |
| net_win_rate | 0.4935 |
| gross_profit_factor | 0.9814 |
| gross_win_rate | 0.4935 |
| sharpe_ratio | -2.7796 |
| sortino_ratio | -0.9261 |
| max_drawdown | 0.4727 |
| cagr | -0.3586 |
| net_avg_win | 67.3523 |
| net_avg_loss | -95.0192 |
| avg_hold_time_bars | 20.1895 |
| exposure | 0.5148 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
