# EMA Hourly Continuation — SPA/USDT P55_89

**Symbol:** SPA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.2928 |
| net_win_rate | 0.3711 |
| gross_profit_factor | 0.6413 |
| gross_win_rate | 0.3969 |
| sharpe_ratio | -9.1752 |
| sortino_ratio | -3.5167 |
| max_drawdown | 0.9076 |
| cagr | -0.8209 |
| net_avg_win | 26.0291 |
| net_avg_loss | -52.4590 |
| avg_hold_time_bars | 5.5309 |
| exposure | 0.1788 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
