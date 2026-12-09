# EMA Hourly Continuation — SPA/USDT P8_144

**Symbol:** SPA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 319 |
| net_profit_factor | 0.4820 |
| net_win_rate | 0.4169 |
| gross_profit_factor | 0.7343 |
| gross_win_rate | 0.4263 |
| sharpe_ratio | -5.3557 |
| sortino_ratio | -1.8251 |
| max_drawdown | 0.7025 |
| cagr | -0.5819 |
| net_avg_win | 48.7681 |
| net_avg_loss | -72.3531 |
| avg_hold_time_bars | 23.9373 |
| exposure | 0.6363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
