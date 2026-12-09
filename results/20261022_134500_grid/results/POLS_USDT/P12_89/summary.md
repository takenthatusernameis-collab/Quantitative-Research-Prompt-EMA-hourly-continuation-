# EMA Hourly Continuation — POLS/USDT P12_89

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.3692 |
| net_win_rate | 0.3515 |
| gross_profit_factor | 0.6065 |
| gross_win_rate | 0.3628 |
| sharpe_ratio | -9.6397 |
| sortino_ratio | -4.2299 |
| max_drawdown | 0.9435 |
| cagr | -0.8693 |
| net_avg_win | 29.3686 |
| net_avg_loss | -43.1190 |
| avg_hold_time_bars | 12.2143 |
| exposure | 0.5415 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
