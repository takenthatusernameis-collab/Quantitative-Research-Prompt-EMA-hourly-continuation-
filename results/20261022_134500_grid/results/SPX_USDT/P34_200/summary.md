# EMA Hourly Continuation — SPX/USDT P34_200

**Symbol:** SPX/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 204 |
| net_profit_factor | 0.6536 |
| net_win_rate | 0.4559 |
| gross_profit_factor | 0.8480 |
| gross_win_rate | 0.4559 |
| sharpe_ratio | -2.6814 |
| sortino_ratio | -0.7313 |
| max_drawdown | 0.3821 |
| cagr | -0.2904 |
| net_avg_win | 76.5804 |
| net_avg_loss | -98.1617 |
| avg_hold_time_bars | 32.3725 |
| exposure | 0.5458 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
