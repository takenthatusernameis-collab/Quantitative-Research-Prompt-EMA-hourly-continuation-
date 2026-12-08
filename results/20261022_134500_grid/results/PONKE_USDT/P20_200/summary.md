# EMA Hourly Continuation — PONKE/USDT P20_200

**Symbol:** PONKE/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.4862 |
| net_win_rate | 0.3870 |
| gross_profit_factor | 0.6711 |
| gross_win_rate | 0.3908 |
| sharpe_ratio | -5.0818 |
| sortino_ratio | -1.5490 |
| max_drawdown | 0.6454 |
| cagr | -0.5247 |
| net_avg_win | 60.1564 |
| net_avg_loss | -78.0960 |
| avg_hold_time_bars | 31.8008 |
| exposure | 0.6861 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
