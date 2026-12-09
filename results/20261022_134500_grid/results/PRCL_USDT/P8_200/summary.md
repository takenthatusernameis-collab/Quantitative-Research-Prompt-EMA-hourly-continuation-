# EMA Hourly Continuation — PRCL/USDT P8_200

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.4581 |
| net_win_rate | 0.3838 |
| gross_profit_factor | 0.6634 |
| gross_win_rate | 0.3943 |
| sharpe_ratio | -6.8227 |
| sortino_ratio | -2.5130 |
| max_drawdown | 0.8235 |
| cagr | -0.7072 |
| net_avg_win | 46.9574 |
| net_avg_loss | -63.8540 |
| avg_hold_time_bars | 21.5509 |
| exposure | 0.6822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
