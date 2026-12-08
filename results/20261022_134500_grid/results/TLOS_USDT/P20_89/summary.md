# EMA Hourly Continuation — TLOS/USDT P20_89

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 274 |
| net_profit_factor | 0.5021 |
| net_win_rate | 0.4672 |
| gross_profit_factor | 0.9254 |
| gross_win_rate | 0.4781 |
| sharpe_ratio | -4.8095 |
| sortino_ratio | -1.5084 |
| max_drawdown | 0.6533 |
| cagr | -0.5300 |
| net_avg_win | 50.7851 |
| net_avg_loss | -88.6684 |
| avg_hold_time_bars | 16.2263 |
| exposure | 0.3705 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
