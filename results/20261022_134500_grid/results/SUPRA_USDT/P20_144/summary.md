# EMA Hourly Continuation — SUPRA/USDT P20_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.6177 |
| net_win_rate | 0.4402 |
| gross_profit_factor | 0.8218 |
| gross_win_rate | 0.4429 |
| sharpe_ratio | -4.2783 |
| sortino_ratio | -1.5543 |
| max_drawdown | 0.6750 |
| cagr | -0.5254 |
| net_avg_win | 63.8183 |
| net_avg_loss | -81.2421 |
| avg_hold_time_bars | 17.5788 |
| exposure | 0.5391 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
