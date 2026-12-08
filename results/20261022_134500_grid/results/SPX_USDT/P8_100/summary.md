# EMA Hourly Continuation — SPX/USDT P8_100

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.6397 |
| net_win_rate | 0.4559 |
| gross_profit_factor | 0.8768 |
| gross_win_rate | 0.4584 |
| sharpe_ratio | -4.2217 |
| sortino_ratio | -1.5998 |
| max_drawdown | 0.6596 |
| cagr | -0.5326 |
| net_avg_win | 63.7748 |
| net_avg_loss | -83.5419 |
| avg_hold_time_bars | 19.5139 |
| exposure | 0.6403 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
