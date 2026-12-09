# EMA Hourly Continuation — BRISE/USDT P26_89

**Symbol:** BRISE/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.3720 |
| net_win_rate | 0.3280 |
| gross_profit_factor | 0.5692 |
| gross_win_rate | 0.3280 |
| sharpe_ratio | -10.6776 |
| sortino_ratio | -4.8672 |
| max_drawdown | 0.9572 |
| cagr | -0.8986 |
| net_avg_win | 30.9666 |
| net_avg_loss | -40.6189 |
| avg_hold_time_bars | 6.5143 |
| exposure | 0.3029 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
