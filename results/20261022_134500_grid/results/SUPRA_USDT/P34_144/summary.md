# EMA Hourly Continuation — SUPRA/USDT P34_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 405 |
| net_profit_factor | 0.5193 |
| net_win_rate | 0.4148 |
| gross_profit_factor | 0.7257 |
| gross_win_rate | 0.4148 |
| sharpe_ratio | -5.8062 |
| sortino_ratio | -2.2140 |
| max_drawdown | 0.7869 |
| cagr | -0.6590 |
| net_avg_win | 49.5708 |
| net_avg_loss | -67.6686 |
| avg_hold_time_bars | 9.0025 |
| exposure | 0.3038 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
