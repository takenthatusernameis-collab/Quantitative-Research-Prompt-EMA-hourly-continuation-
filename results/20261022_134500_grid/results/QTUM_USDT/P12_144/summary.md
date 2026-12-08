# EMA Hourly Continuation — QTUM/USDT P12_144

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 110 |
| net_profit_factor | 0.7899 |
| net_win_rate | 0.5091 |
| gross_profit_factor | 1.0335 |
| gross_win_rate | 0.5091 |
| sharpe_ratio | -0.9879 |
| sortino_ratio | -0.2010 |
| max_drawdown | 0.1388 |
| cagr | -0.0890 |
| net_avg_win | 80.4659 |
| net_avg_loss | -105.6378 |
| avg_hold_time_bars | 91.5000 |
| exposure | 0.8387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
