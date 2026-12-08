# EMA Hourly Continuation — ORDER/USDT P50_55

**Symbol:** ORDER/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 425 |
| net_profit_factor | 0.2904 |
| net_win_rate | 0.3835 |
| gross_profit_factor | 0.9165 |
| gross_win_rate | 0.4565 |
| sharpe_ratio | -10.7788 |
| sortino_ratio | -4.3823 |
| max_drawdown | 0.9579 |
| cagr | -0.8994 |
| net_avg_win | 24.0241 |
| net_avg_loss | -51.4709 |
| avg_hold_time_bars | 2.7506 |
| exposure | 0.0974 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
