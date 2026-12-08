# EMA Hourly Continuation — CAT/USDT P20_200

**Symbol:** CAT/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.6036 |
| net_win_rate | 0.4537 |
| gross_profit_factor | 0.8079 |
| gross_win_rate | 0.4537 |
| sharpe_ratio | -3.0045 |
| sortino_ratio | -0.8627 |
| max_drawdown | 0.4332 |
| cagr | -0.3332 |
| net_avg_win | 62.9795 |
| net_avg_loss | -86.6720 |
| avg_hold_time_bars | 33.3921 |
| exposure | 0.6317 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
