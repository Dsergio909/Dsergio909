I analyze data to find where a process loses time, and I use AI to automate repetitive tasks. I have a degree in International Business.<br>
**I'm looking for remote or hybrid work (Bogotá)** in data analysis, process automation, AI operations or AI content.

The code in my projects is written by Claude, an AI. I define the problem, set the rules and check the numbers.

**In use since November 23, 2026:** [Shipping requests](https://github.com/Dsergio909/solicitudes-envio-demo#english-version), an independent project for a real user. Orders come in through a form and Excel builds the shipping sheet. The public copy uses made-up data.

[Resume](https://dsergio909.github.io/cv/Sergio_Garcia_Celis_Resume.pdf)&emsp;[Portfolio](https://dsergio909.github.io/?lang=en)&emsp;[LinkedIn](https://linkedin.com/in/sergio-david-garcia-celis-836b8a250)&emsp;[dsergio909@gmail.com](mailto:dsergio909@gmail.com)&emsp;[Español](https://github.com/Dsergio909)

## Late orders get stuck with the carrier

<p><picture>
  <source media="(max-width: 590px)" srcset="assets/pedido-en-cel.svg">
  <source media="(max-width: 944px), (min-width: 1012px) and (max-width: 1200px)" srcset="assets/pedido-en-med.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/pedido-en-osc.svg">
  <img src="assets/pedido-en.svg" width="100%" alt="Average days per order, on the same scale. Arrived on time: 3.0 days of handling and 8.0 with the carrier, 11.0 in total. Arrived late: 6.0 days of handling and 27.9 with the carrier, 33.9 in total.">
</picture></p>

I went through 99,441 orders from Olist, an online store in Brazil, with SQL and Power BI. Handling means approving the payment and getting the order ready. 6.8% of deliveries arrive late, and in 77.6% of those the seller had shipped on time. When an order is a week or more late, the customer's score drops from 4.29 to 1.73 out of 5.

[Code and results](https://github.com/Dsergio909/olist-logistica-sql/blob/main/README.en.md)&emsp;[Dashboard PDF (in Spanish)](https://github.com/Dsergio909/olist-logistica-sql/blob/main/tablero.pdf)

## From 13 manual tasks to 6, in a sample admissions process

<p><picture>
  <source media="(max-width: 590px)" srcset="assets/tareas-en-cel.svg">
  <source media="(max-width: 944px), (min-width: 1012px) and (max-width: 1200px)" srcset="assets/tareas-en-med.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tareas-en-osc.svg">
  <img src="assets/tareas-en.svg" width="100%" alt="Tasks done by hand in a sample admissions process. 8 are no longer done by hand and appear crossed out: copy the data to Excel, check for duplicates, update the row, ask for what is missing, complete the row, check for open spots, tell them it is full and record the result. 5 are still done by hand: write to set a time, book the interview, hold the interview, decide on admission and share the decision. 1 is new: review unclear cases. Before: 8 plus 5, 13. Now: 5 plus 1, 6.">
</picture></p>

The school and the data are made up. I used n8n, HubSpot and Airtable. There is no AI here: unclear cases go to a person, with the reason. In a simulator, 60&nbsp;of&nbsp;60 applications ended up where they should. With real accounts I tested 12: 7&nbsp;went&nbsp;in, 4&nbsp;went to review and 1&nbsp;was a duplicate.

[Code](https://github.com/Dsergio909/embudo-admision-crm)&emsp;[The process, before and after](https://github.com/Dsergio909/embudo-admision-crm/blob/main/proceso/README.md)

## Supplier Radar stops a suspicious bank account change

<p><picture>
  <source media="(max-width: 590px)" srcset="assets/radar-en-cel.svg">
  <source media="(max-width: 944px), (min-width: 1012px) and (max-width: 1200px)" srcset="assets/radar-en-med.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/radar-en-osc.webp">
  <img src="assets/radar-en.webp" width="100%" alt="Two crops of the Supplier Radar screen. In one, an urgent email in Spanish from Compras Papelería Andina asks to update its bank account for the next payment. In the other, the decision says it needs review: Gmail could not verify who sent the email, the change is never accepted by email, and someone has to call the number already on the supplier record.">
</picture></p>

Supplier Radar reads emails and documents from suppliers. This email, in Spanish, asks to update the supplier's bank account for the next payment. The account does not change until a person calls the supplier and confirms it. The program decides with rules, not AI. Out of 201 hard-to-read photos of documents it read 159 correctly. It leaves the unclear ones to a person, and it recorded none with errors. Apps Script, made-up data.

[Try the demo](https://dsergio909.github.io/supplier-radar/)&emsp;[Code](https://github.com/Dsergio909/supplier-radar)

## Agents and reels for a 3D&nbsp;printing&nbsp;shop

<picture><source media="(max-width: 590px)" srcset="assets/gata-y-arete.webp" width="520"><img align="right" src="assets/gata-y-arete.webp" width="300" alt="Two frames from the same reel: a white cat with red flowers, made with AI, and an earring shaped like a skull cat, rendered in Blender"></picture>

I collaborate with FoxyMaker3D. I use AI agents for design and marketing, connected to Blender, Bambu Studio and DaVinci Resolve (through MCP). I learned to define the task well before launching more agents: with 9 well-scoped ones, all 9 finished; out of 189 launched at once, 165&nbsp;did&nbsp;not.

In the reels the product comes from Blender, because AI distorts it. Here the cat is AI and the earring is a render of the real model.

[The agents case](https://dsergio909.github.io/?lang=en#caso-foxy)&emsp;[The reels](https://dsergio909.github.io/?lang=en#contenido)&emsp;[Costing&nbsp;template](https://github.com/Dsergio909/taller3d-costos#english), made-up&nbsp;data<br clear="all">

## Other work

- [Colombian exports](https://github.com/Dsergio909/comercio-exterior-colombia/blob/main/README.en.md): up 13.3% from January to September 2026 against the same months of 2025, more than half of it from gold. I checked 3,706,749 records from DANE, Colombia's statistics office, with SQL and Power BI, and the 13 figures I compared match its bulletins (less than 0.5% apart).
- [GA4 revenue](https://github.com/Dsergio909/ga4-cuadre-embudo-bigquery): in an online store (Google's public sample) I found 320 repeated purchase records that inflate revenue by about 21,500 dollars.
- [Domestic flights](https://github.com/Dsergio909/vuelos-colombia/blob/main/README.en.md): in 2023 the airlines Viva and Ultra stopped flying. Avianca and LATAM carried 62.3% of Colombia's domestic passengers in 2022 and 77.9% in 2023.
- [Supplier Scout](https://github.com/Dsergio909/supplier-scout) ([demo](https://dsergio909.github.io/supplier-scout/)): finds suppliers in Colombian government contracts. I checked 58 by tax ID and all 58 do have contracts with the government.
- [Payment reconciliation](https://github.com/Dsergio909/pad-conciliacion-recaudos): Power Automate matches statements from 3 banks with open invoices. Made-up data.
- [Mesa de Cotejo](https://github.com/Dsergio909/mesa-de-cotejo) ([demo](https://dsergio909.github.io/mesa-de-cotejo/#en)): helps answer identity theft claims on time. Code works out the deadline, not AI. Made-up data.

I use SQL (DuckDB and BigQuery), Power BI, Excel, basic Python, n8n, Power Automate, Apps Script, HubSpot, Airtable and Claude Code. The admissions, GA4 and payment reconciliation repositories are in Spanish.
