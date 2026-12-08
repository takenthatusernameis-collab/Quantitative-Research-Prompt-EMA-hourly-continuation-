# EMA Hourly Continuation — C98/USDT P50_144

**Symbol:** C98/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 258 |
| net_profit_factor | 0.6177 |
| net_win_rate | 0.4884 |
| gross_profit_factor | 0.9609 |
| gross_win_rate | 0.4922 |
| sharpe_ratio | -3.0635 |
| sortino_ratio | -0.9353 |
| max_drawdown | 0.4657 |
| cagr | -0.3613 |
| net_avg_win | 58.8447 |
| net_avg_loss | -90.9348 |
| avg_hold_time_bars | 15.9767 |
| exposure | 0.3435 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
