# EMA Hourly Continuation — ORDER/USDT P8_34

**Symbol:** ORDER/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 702 |
| net_profit_factor | 0.5305 |
| net_win_rate | 0.4530 |
| gross_profit_factor | 0.8797 |
| gross_win_rate | 0.4701 |
| sharpe_ratio | -7.4889 |
| sortino_ratio | -3.7523 |
| max_drawdown | 0.9215 |
| cagr | -0.8413 |
| net_avg_win | 32.6711 |
| net_avg_loss | -51.0046 |
| avg_hold_time_bars | 6.1282 |
| exposure | 0.3585 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
