# EMA Hourly Continuation — WOD/USDT P12_144

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.4640 |
| net_win_rate | 0.4254 |
| gross_profit_factor | 0.7656 |
| gross_win_rate | 0.4349 |
| sharpe_ratio | -5.0832 |
| sortino_ratio | -1.7013 |
| max_drawdown | 0.6889 |
| cagr | -0.5654 |
| net_avg_win | 43.9624 |
| net_avg_loss | -70.1495 |
| avg_hold_time_bars | 24.0794 |
| exposure | 0.6321 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
