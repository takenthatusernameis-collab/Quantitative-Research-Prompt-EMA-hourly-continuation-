# EMA Hourly Continuation — ALEPH/USDT P20_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.4892 |
| net_win_rate | 0.4629 |
| gross_profit_factor | 0.8014 |
| gross_win_rate | 0.4686 |
| sharpe_ratio | -4.8160 |
| sortino_ratio | -1.6893 |
| max_drawdown | 0.7239 |
| cagr | -0.5673 |
| net_avg_win | 40.3495 |
| net_avg_loss | -71.0737 |
| avg_hold_time_bars | 11.0629 |
| exposure | 0.3227 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
