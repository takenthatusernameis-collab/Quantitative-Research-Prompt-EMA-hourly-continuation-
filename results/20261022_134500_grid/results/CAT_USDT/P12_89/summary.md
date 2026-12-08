# EMA Hourly Continuation — CAT/USDT P12_89

**Symbol:** CAT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 436 |
| net_profit_factor | 0.5023 |
| net_win_rate | 0.4174 |
| gross_profit_factor | 0.7646 |
| gross_win_rate | 0.4312 |
| sharpe_ratio | -6.1223 |
| sortino_ratio | -2.4229 |
| max_drawdown | 0.8060 |
| cagr | -0.6892 |
| net_avg_win | 44.2618 |
| net_avg_loss | -63.1433 |
| avg_hold_time_bars | 14.7431 |
| exposure | 0.5357 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
