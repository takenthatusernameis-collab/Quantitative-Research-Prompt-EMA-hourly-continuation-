# EMA Hourly Continuation — XAVA/USDT P50_144

**Symbol:** XAVA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.5151 |
| net_win_rate | 0.4776 |
| gross_profit_factor | 0.9780 |
| gross_win_rate | 0.5025 |
| sharpe_ratio | -3.5415 |
| sortino_ratio | -0.9669 |
| max_drawdown | 0.4930 |
| cagr | -0.3666 |
| net_avg_win | 51.4496 |
| net_avg_loss | -91.3257 |
| avg_hold_time_bars | 18.1393 |
| exposure | 0.3038 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
