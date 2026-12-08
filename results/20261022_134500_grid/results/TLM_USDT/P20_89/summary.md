# EMA Hourly Continuation — TLM/USDT P20_89

**Symbol:** TLM/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 434 |
| net_profit_factor | 0.4741 |
| net_win_rate | 0.4332 |
| gross_profit_factor | 0.7629 |
| gross_win_rate | 0.4470 |
| sharpe_ratio | -6.1934 |
| sortino_ratio | -2.4338 |
| max_drawdown | 0.8093 |
| cagr | -0.6941 |
| net_avg_win | 38.6109 |
| net_avg_loss | -62.2391 |
| avg_hold_time_bars | 9.6889 |
| exposure | 0.3475 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
