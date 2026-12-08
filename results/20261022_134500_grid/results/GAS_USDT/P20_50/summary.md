# EMA Hourly Continuation — GAS/USDT P20_50

**Symbol:** GAS/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 521 |
| net_profit_factor | 0.3544 |
| net_win_rate | 0.3916 |
| gross_profit_factor | 0.7424 |
| gross_win_rate | 0.4242 |
| sharpe_ratio | -9.7089 |
| sortino_ratio | -4.2824 |
| max_drawdown | 0.9449 |
| cagr | -0.8766 |
| net_avg_win | 25.3773 |
| net_avg_loss | -46.0807 |
| avg_hold_time_bars | 5.9386 |
| exposure | 0.2578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
