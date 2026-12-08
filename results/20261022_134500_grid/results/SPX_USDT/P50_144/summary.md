# EMA Hourly Continuation — SPX/USDT P50_144

**Symbol:** SPX/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.5744 |
| net_win_rate | 0.4479 |
| gross_profit_factor | 0.8697 |
| gross_win_rate | 0.4543 |
| sharpe_ratio | -4.6261 |
| sortino_ratio | -1.5554 |
| max_drawdown | 0.6639 |
| cagr | -0.5343 |
| net_avg_win | 61.9550 |
| net_avg_loss | -87.5247 |
| avg_hold_time_bars | 9.6845 |
| exposure | 0.2537 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
