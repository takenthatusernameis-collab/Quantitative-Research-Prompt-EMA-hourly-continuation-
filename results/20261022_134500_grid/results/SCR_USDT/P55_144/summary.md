# EMA Hourly Continuation — SCR/USDT P55_144

**Symbol:** SCR/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.6493 |
| net_win_rate | 0.5071 |
| gross_profit_factor | 1.0165 |
| gross_win_rate | 0.5071 |
| sharpe_ratio | -2.9584 |
| sortino_ratio | -0.9382 |
| max_drawdown | 0.4742 |
| cagr | -0.3684 |
| net_avg_win | 60.4799 |
| net_avg_loss | -95.8259 |
| avg_hold_time_bars | 11.6879 |
| exposure | 0.2747 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
