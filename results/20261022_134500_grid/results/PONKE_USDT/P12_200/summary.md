# EMA Hourly Continuation — PONKE/USDT P12_200

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.6075 |
| net_win_rate | 0.4538 |
| gross_profit_factor | 0.8643 |
| gross_win_rate | 0.4538 |
| sharpe_ratio | -3.5018 |
| sortino_ratio | -1.0033 |
| max_drawdown | 0.5105 |
| cagr | -0.3942 |
| net_avg_win | 71.5866 |
| net_avg_loss | -97.8985 |
| avg_hold_time_bars | 39.7353 |
| exposure | 0.7817 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
