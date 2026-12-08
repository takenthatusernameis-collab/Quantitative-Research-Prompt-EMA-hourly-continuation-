# EMA Hourly Continuation — GRASS/USDT P20_89

**Symbol:** GRASS/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.7090 |
| net_win_rate | 0.4922 |
| gross_profit_factor | 1.0111 |
| gross_win_rate | 0.5026 |
| sharpe_ratio | -2.8384 |
| sortino_ratio | -1.0696 |
| max_drawdown | 0.5107 |
| cagr | -0.3952 |
| net_avg_win | 63.8338 |
| net_avg_loss | -87.2785 |
| avg_hold_time_bars | 13.0259 |
| exposure | 0.4190 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
