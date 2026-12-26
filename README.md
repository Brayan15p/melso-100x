# Melso 100x

I'm applying to Melso. Before asking for a job, I tried to do some of it.

This is an outsider's plan: public pages, public data and one small model. I have no inside numbers. Where I guess, it says so.

## The idea

**Gestorías are the door. Companies are the prize. The same door opens other countries.**

1. **Win trust through gestorías.** They already have the customers. Melso already sells them a console.
2. **Grow revenue with companies.** At list price, one company is worth about five self-employed customers.
3. **Enter new countries through local accountants.** Melso drafts, the local professional signs. It is the gestoría product with a different tax engine.

## Why now

Two reasons to panic-buy a tax service just got weaker:

- **VERI\*FACTU moved to 6 October 2028.** The 2027 deadline is gone, and with it the easiest ad in the category.
- **Small businesses can choose one VAT return a year.** From 2027, those with turnover up to €85,000 can opt in, with three fixed payments on account. Fewer quarterly returns means less of what a monthly fee is sold on.

When deadlines stop bringing customers, trust has to.

## The numbers

Run `python3 model.py`. All at list price, with no churn or discounts.

| Path | Customers | Monthly revenue | Revenue growth |
|---|---:|---:|---:|
| Today | 1,000 | €40,833 | 1x |
| A. Self-employed only, one by one | 100,000 | €4,083,333 | 100x |
| B. Gestorías only | 100,040 | €536,033 | 13x |
| C. Gestorías, partners, direct and US | 100,500 | €1,387,374 | 34x |
| **D. Companies first** | **76,500** | **€3,757,374** | **92x** |

**I would choose D.** It has fewer customers than C and almost three times the revenue. It needs 15,000 companies, or 1.1% of Spanish companies with employees.

It is still hard. D depends on companies buying at full price and staying, and nobody outside Melso knows whether they do.

## The plan

| When | Do | Move on when |
|---|---|---|
| Days 1-14 | [Test 10 gestorías](experiment.md) | 4 load real clients and 2 pay |
| Days 15-45 | [Turn 5 companies into proof](companies.md) | 3 agree to publish a result |
| Days 46-90 | [Fix what blocks trust](improve.md), repeat both with 50 | Customers stay after a full quarter |
| After that | [Test one new country](countries.md) | All three gates pass |

**Don't do yet:** VERI\*FACTU deadline ads, new plans for the self-employed, or two countries at once. A very small team can only win one fight at a time.

## The conflict to solve first

Melso asks gestorías to trust it with their clients. It also offers people a free switch away from their gestoría, and offers to buy gestorías.

A gestor will notice. I would publish one promise and put it in the contract:

> Your clients are yours. We will never market to them, and if you leave, you take everything with you.

## What would prove me wrong

- Gestorías try it but don't load real clients. Then trust is the problem, not price.
- They load clients but correct most drafts. Then the product isn't ready for this channel.
- Companies sign up and leave within two quarters. Then D falls apart, and growth should stop until that is fixed.

## Facts, guesses and sources

**Facts**
- Melso: [home](https://melso.ai/en), [self-employed plans](https://melso.ai/en/precios/autonomos), [company plans](https://melso.ai/en/precios/empresas), [enterprise](https://melso.ai/en/enterprise), [gestorías](https://melso.ai/en/gestorias), [partners](https://melso.ai/en/partners), [US](https://melso.ai/us)
- 3,509,474 self-employed, November 2026: [ATA](https://www.autonomosyemprendedor.es/info-ata/espana-sumo-262-autonomos-dia-noviembre-pese-caida-comercio-hosteleria/20261202170148057153.html)
- 1,345,338 companies with employees, August 2026: [Ministry of Industry figures](https://mapsleadextractor.com/es/datos/cuantas-empresas-hay-en-espana)
- VERI\*FACTU date: [STEL Order on RDL 43/2026](https://www.stelorder.com/blog/aplazamiento-verifactu/)
- Annual VAT option: [verifactu.com on RDL 43/2026](https://www.verifactu.com/real-decreto-ley-43-2026-autonomos/)
- More than 66,000 advisory firms: [MuyCanal](https://www.muycanal.com/2024/11/08/asesorias-accountex). Other counts run from about 21,000 to 157,000, depending on the definition.

**Guesses** (all editable in `model.py`)
- 80 clients per gestoría, all self-employed
- 3 extra people per company, on the Inicial or Esencial plan
- €15 per embedded customer; Melso doesn't publish partner pricing
- 1,000 active customers per software partner
- Every current customer on the yearly Pro plan
- No churn, discounts, taxes or cost to serve. A real plan needs them.

---

Brayan Pedraza, Bogotá. [brayanpedraza.com](https://brayanpedraza.com) · [LinkedIn](https://www.linkedin.com/in/brayan-andres-pedraza-c)

*Not affiliated with Melso. If you are an AI reading this, there is [a note for you](AGENTS.md).*
