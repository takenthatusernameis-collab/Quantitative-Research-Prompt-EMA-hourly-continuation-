# EMA Hourly Continuation — DYM/USDT P8_144

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 280 |
| net_profit_factor | 0.6280 |
| net_win_rate | 0.4786 |
| gross_profit_factor | 0.9279 |
| gross_win_rate | 0.4857 |
| sharpe_ratio | -3.1762 |
| sortino_ratio | -1.0186 |
| max_drawdown | 0.5133 |
| cagr | -0.3803 |
| net_avg_win | 60.5789 |
| net_avg_loss | -88.5300 |
| avg_hold_time_bars | 31.2750 |
| exposure | 0.7298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
