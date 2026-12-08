# EMA Hourly Continuation — F/USDT P55_144

**Symbol:** F/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.5375 |
| net_win_rate | 0.4342 |
| gross_profit_factor | 0.8314 |
| gross_win_rate | 0.4448 |
| sharpe_ratio | -4.7292 |
| sortino_ratio | -1.5109 |
| max_drawdown | 0.6311 |
| cagr | -0.5172 |
| net_avg_win | 60.1097 |
| net_avg_loss | -85.8144 |
| avg_hold_time_bars | 12.3488 |
| exposure | 0.2892 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
