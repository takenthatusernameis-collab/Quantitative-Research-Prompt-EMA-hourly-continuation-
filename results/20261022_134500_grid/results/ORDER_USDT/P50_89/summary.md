# EMA Hourly Continuation — ORDER/USDT P50_89

**Symbol:** ORDER/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 351 |
| net_profit_factor | 0.5375 |
| net_win_rate | 0.4644 |
| gross_profit_factor | 0.9496 |
| gross_win_rate | 0.4786 |
| sharpe_ratio | -5.1135 |
| sortino_ratio | -1.8493 |
| max_drawdown | 0.7038 |
| cagr | -0.5804 |
| net_avg_win | 49.5887 |
| net_avg_loss | -79.9969 |
| avg_hold_time_bars | 6.0285 |
| exposure | 0.1763 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
