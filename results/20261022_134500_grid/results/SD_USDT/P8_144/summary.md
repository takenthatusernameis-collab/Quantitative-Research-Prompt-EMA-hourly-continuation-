# EMA Hourly Continuation — SD/USDT P8_144

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.5404 |
| net_win_rate | 0.4402 |
| gross_profit_factor | 0.7631 |
| gross_win_rate | 0.4429 |
| sharpe_ratio | -4.5876 |
| sortino_ratio | -1.6676 |
| max_drawdown | 0.6928 |
| cagr | -0.5468 |
| net_avg_win | 48.2514 |
| net_avg_loss | -70.2132 |
| avg_hold_time_bars | 21.6060 |
| exposure | 0.6573 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
