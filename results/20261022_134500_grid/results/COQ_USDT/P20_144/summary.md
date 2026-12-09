# EMA Hourly Continuation — COQ/USDT P20_144

**Symbol:** COQ/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.5169 |
| net_win_rate | 0.3926 |
| gross_profit_factor | 0.6861 |
| gross_win_rate | 0.3926 |
| sharpe_ratio | -5.8436 |
| sortino_ratio | -2.1673 |
| max_drawdown | 0.7650 |
| cagr | -0.6393 |
| net_avg_win | 54.4183 |
| net_avg_loss | -68.0336 |
| avg_hold_time_bars | 14.5703 |
| exposure | 0.4577 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
