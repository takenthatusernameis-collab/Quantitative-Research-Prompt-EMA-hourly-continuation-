# EMA Hourly Continuation — ESE/USDT P55_200

**Symbol:** ESE/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.5440 |
| net_win_rate | 0.4240 |
| gross_profit_factor | 0.7411 |
| gross_win_rate | 0.4298 |
| sharpe_ratio | -3.3333 |
| sortino_ratio | -0.8629 |
| max_drawdown | 0.6822 |
| cagr | -0.3369 |
| net_avg_win | 52.9496 |
| net_avg_loss | -71.6460 |
| avg_hold_time_bars | 24.1842 |
| exposure | 0.3760 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
