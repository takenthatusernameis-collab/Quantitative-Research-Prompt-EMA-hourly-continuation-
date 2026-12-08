# EMA Hourly Continuation — ORDER/USDT P34_100

**Symbol:** ORDER/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 336 |
| net_profit_factor | 0.5640 |
| net_win_rate | 0.4643 |
| gross_profit_factor | 0.8929 |
| gross_win_rate | 0.4732 |
| sharpe_ratio | -4.3856 |
| sortino_ratio | -1.5214 |
| max_drawdown | 0.6391 |
| cagr | -0.5207 |
| net_avg_win | 52.6413 |
| net_avg_loss | -80.8893 |
| avg_hold_time_bars | 10.3780 |
| exposure | 0.2906 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
