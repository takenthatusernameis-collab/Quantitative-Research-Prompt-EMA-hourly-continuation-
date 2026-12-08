# EMA Hourly Continuation — HMSTR/USDT P8_55

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 444 |
| net_profit_factor | 0.4865 |
| net_win_rate | 0.4527 |
| gross_profit_factor | 0.8385 |
| gross_win_rate | 0.4640 |
| sharpe_ratio | -5.8766 |
| sortino_ratio | -2.3547 |
| max_drawdown | 0.8035 |
| cagr | -0.6823 |
| net_avg_win | 37.3289 |
| net_avg_loss | -63.4721 |
| avg_hold_time_bars | 16.2432 |
| exposure | 0.6010 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
