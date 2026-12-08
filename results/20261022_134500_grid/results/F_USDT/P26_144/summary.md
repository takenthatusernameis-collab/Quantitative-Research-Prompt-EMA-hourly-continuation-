# EMA Hourly Continuation — F/USDT P26_144

**Symbol:** F/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.6373 |
| net_win_rate | 0.4591 |
| gross_profit_factor | 0.9041 |
| gross_win_rate | 0.4626 |
| sharpe_ratio | -3.6241 |
| sortino_ratio | -1.1570 |
| max_drawdown | 0.5691 |
| cagr | -0.4252 |
| net_avg_win | 72.4102 |
| net_avg_loss | -96.4317 |
| avg_hold_time_bars | 21.1317 |
| exposure | 0.4948 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
