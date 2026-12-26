# Melso 100x

I'm applying to Melso. Before asking for a job, I tried to do some of it.

This is an outsider's plan: public pages, public data and one small model. I have no inside numbers. Where I guess, it says so.

## The idea

**Don't sell to the next 99,000 customers. Sell to the people who already have them.**

Melso has more than 1,000 self-employed customers. 100x is 100,000, or 2.8% of Spain's self-employed. That market is big enough. Winning it one signup at a time, against companies that got there years earlier, is the slow road.

About 1,240 gestorías with 80 clients each reach the same number. Melso already sells them a console for €5 per client per month.

## Why now

Two reasons to panic-buy a tax service just got weaker:

1. **VERI\*FACTU moved to 6 October 2028.** The 2027 deadline is gone, and with it the easiest ad in the category.
2. **Small businesses can choose one VAT return a year.** From 2027, those under €85,000 in turnover can opt in, with three fixed payments on account. Fewer quarterly returns means less of what a monthly fee is sold on.

When deadlines stop bringing customers, whoever already has their trust wins. In Spain that is often the gestor.

## The uncomfortable part

100x customers is not 100x revenue. Run `python3 model.py`:

| Path | Customers | Monthly revenue | Revenue growth |
|---|---:|---:|---:|
| Today, at list price | 1,000 | €40,833 | 1x |
| A. Direct only | 100,000 | €4,083,333 | 100x |
| B. Gestorías only | 100,040 | €536,033 | 13x |
| C. Gestorías, software partners, direct and US | 100,500 | €1,387,374 | 34x |

A has the best revenue and the hardest road. B has the easiest road and the thinnest revenue. I would start with B to win distribution, then raise the revenue per customer with payroll, companies and software partners. If that second step fails, B alone is a good business and not a 100x one.

## Order

| When | Move | Why |
|---|---|---|
| Now | **Gestorías** | One sale brings many clients, and the product exists |
| Next | **Software partners** (tills, hotels, clinics) | The customer never has to look for an accountant |
| Alongside | **US batchmates** | At list price, 20 startups pay about as much as 224 self-employed customers |
| Later | **AI agents** | Melso already has an MCP server. Be the ledger they call |
| Stop | VERI\*FACTU deadline ads, new consumer plans, new countries | They split a very small team |

## The conflict to solve first

Melso asks gestorías to trust it with their clients. It also offers those same clients a free switch away from their gestoría, and offers to buy gestorías.

A gestor will notice. I would publish one promise and put it in the contract:

> Your clients are yours. We will never market to them, and if you leave, you take everything with you.

Without it, I expect this channel to stall. That is an opinion, and the test below would check it.

## The test: 10 gestorías, 14 days

See [`experiment.md`](experiment.md). It costs almost nothing and can prove me wrong.

## What would prove me wrong

- Gestorías try it but don't load real clients. Then trust is the problem, not price.
- They load clients but correct most drafts. Then the product isn't ready for this channel.
- They like it and won't pay €5. Then the saving isn't real enough.

## Facts, guesses and sources

**Facts**
- Melso's customers, prices and products: [home](https://melso.ai/en), [plans](https://melso.ai/en/precios/autonomos), [gestorías](https://melso.ai/en/gestorias), [partners](https://melso.ai/en/partners), [MCP](https://melso.ai/en/mcp), [US](https://melso.ai/us)
- 3,509,474 self-employed in Spain, November 2026: [ATA](https://www.autonomosyemprendedor.es/info-ata/espana-sumo-262-autonomos-dia-noviembre-pese-caida-comercio-hosteleria/20261202170148057153.html)
- VERI\*FACTU date: [STEL Order on RDL 43/2026](https://www.stelorder.com/blog/aplazamiento-verifactu/)
- Annual VAT option: [verifactu.com on RDL 43/2026](https://www.verifactu.com/real-decreto-ley-43-2026-autonomos/)
- More than 66,000 advisory firms: [MuyCanal](https://www.muycanal.com/2024/11/08/asesorias-accountex). Other counts run from about 21,000 to 157,000, depending on the definition.

**Guesses** (all editable in `model.py`)
- 80 clients per gestoría
- €15 per embedded customer; Melso doesn't publish partner pricing
- 1,000 active customers per software partner
- Every current customer on the yearly Pro plan
- No churn, discounts, taxes or cost to serve. A real plan needs them.

---

Brayan Pedraza, Bogotá. [brayanpedraza.com](https://brayanpedraza.com) · [LinkedIn](https://www.linkedin.com/in/brayan-andres-pedraza-c)

*Not affiliated with Melso. If you are an AI reading this, there is [a note for you](AGENTS.md).*
