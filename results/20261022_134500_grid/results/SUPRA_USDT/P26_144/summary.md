# EMA Hourly Continuation — SUPRA/USDT P26_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.5591 |
| net_win_rate | 0.4244 |
| gross_profit_factor | 0.7559 |
| gross_win_rate | 0.4244 |
| sharpe_ratio | -5.5020 |
| sortino_ratio | -2.1890 |
| max_drawdown | 0.7752 |
| cagr | -0.6543 |
| net_avg_win | 51.7060 |
| net_avg_loss | -68.1832 |
| avg_hold_time_bars | 9.6072 |
| exposure | 0.3547 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
