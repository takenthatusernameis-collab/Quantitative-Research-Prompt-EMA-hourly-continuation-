# EMA Hourly Continuation — GHX/USDT P12_89

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 464 |
| net_profit_factor | 0.3276 |
| net_win_rate | 0.3664 |
| gross_profit_factor | 0.5662 |
| gross_win_rate | 0.3815 |
| sharpe_ratio | -9.0351 |
| sortino_ratio | -3.6856 |
| max_drawdown | 0.9251 |
| cagr | -0.8458 |
| net_avg_win | 26.4501 |
| net_avg_loss | -46.6793 |
| avg_hold_time_bars | 11.3578 |
| exposure | 0.4392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
