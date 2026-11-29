---
name: pau-style
description: Write or rewrite newsletters, emails to subscribers and long posts with the way Pau Forner (newsletter «Una Vida Online») gets a message across (hook, one clear promise, numbered practical blocks with repeated 👉 labels, worked examples, recap, one concrete step for today) while keeping the project's own voice. Use it whenever the user says "estilo Pau", "a lo Pau", "como escribe Pau", "con la estructura de Pau", "como las de Una Vida Online", "$pau-style" or "/pau-style", or asks to turn a topic, notes or a draft into a newsletter "que enganche" or "que se lea de un tirón" in Pau's style, even if they only name the topic ("estilo Pau sobre la creatina").
---

# Pau style

This skill borrows Pau Forner's **way of transmitting** (structure, rhythm and persuasion devices), not his voice, his opinions, his topics or his stories. The piece is written in the project's voice and signed by the project's owner. Never copy his sentences, examples or anecdotes, and never mention him in the piece: readers must hear the owner, a borrowed story is dishonest, and copied text is plagiarism.

## 0. Contract

1. **Project**: the one loaded in this session; if unclear, ask.
2. **Read** `projects/<slug>/README.md` and `status.md`.
3. **Voice**: `projects/<slug>/voice.md`; if absent, section 2 of `rules/communication-style.md`, plus the full writing samples that section points to (read at least one long sample). The voice decides the words, the humour and the expressions; this skill decides the architecture.
4. **Config** `projects/<slug>/skills/pau-style.md`. If it does not exist, ask these questions in one message, create the file (parameters and pointers only) and continue:
   - who reads it and what situation they are in, with their 3-5 main fears and desires (propose them from the README and let the user correct);
   - sign-off name and greeting (for example "{nombre}," with the email tool's merge tag);
   - the **own block** (Pau's «De la comunidad»): what the project promotes (product, free tool, community, nothing yet) and its link;
   - whether to include the **share block** in the middle;
   - typical length and how often it is sent;
   - where drafts are saved and which sources to check first (pointers to the project's files);
   - field rules for content (for example, for health: no promised results, cite the study, a doctor's tone of caution), as a pointer if they already live in a project file.
5. **Tools**: through `tools/README.md`. Gmail only when the user asks to look at new emails from Pau to refresh the guide.

## 1. Before writing

- **Topic, reader and promise.** Pin down the reader's problem and the one promise of the piece ("after reading this you will be able to…"). If the user only gave a topic, propose 3 angles, each with subject line and preheader, and let them choose, unless they said "tú decides".
- **Facts.** Take every figure and study from the sources in the config and keep the reference (author, year, journal or link). Pau's credibility rests on exact numbers, so a vague or invented figure ruins the effect. Never invent one.
- **The owner's own material.** Pau's strongest device is his own experience with numbers. Look for it in the project's files (status, decisions, ideas); if there is nothing, ask the user one question ("¿Tienes alguna anécdota o dato tuyo sobre esto?"). If there is still nothing, use a scene from a film or from daily life instead. Never invent an experience.

## 2. Write

Read `references/pau-style-guide.md` (the full analysis, with formulas and examples) and fill in `templates/newsletter.md`. The skeleton, in order:

1. Subject line + preheader.
2. Greeting with the reader's name.
3. Hook (one of the five openings in the guide).
4. Problem and agitation, the objection said out loud ("Ya sé lo que estás pensando…"), credibility.
5. Promise ("Hoy te explico…"), optional list of what is coming, "Vamos a ello."
6. Own block, if the config has one.
7. Main heading with a number and a promise.
8. Optional: the principle first, or the myth to take apart.
9. Numbered blocks, each with one bold sentence and the same 👉 labels in every block.
10. A worked example or a quick calculation ("Haz la cuenta").
11. Share block, in the middle, if the config says so.
12. Recap (🧠 list).
13. Closing line: a short aphorism or contrast.
14. «Tu paso para hoy»: one concrete action that can be done today.
15. Sign-off and signature, optionally a PS or a question to reply to.

Not every piece needs all fifteen parts: a reflective one can drop the 👉 labels and the worked example; a short email can go hook → 3 blocks → step for today. Keep the order of what you use.

**Rewrite mode** (the user brings a draft): keep its facts, sources and the owner's sentences that already work, move them into the skeleton, cut what repeats, and list in three or four lines what you changed.

## 3. Check before delivering

- It sounds like the owner, not like Pau: the voice's expressions and humour are there. Read the opening aloud; if it could be anyone's, rewrite it.
- Paragraphs of one to three lines, with some single punch lines.
- At most one bold sentence per block, and it is the one the reader should remember.
- The 👉 labels are identical across blocks.
- Every number and study has its source; no invented anecdote.
- The field rules in the config are respected (for health: nothing promises a result).
- No filler or stock AI phrases (section 2 of the voice, "never use").
- It ends with one step the reader can take today.

Deliver: the full draft in the chat, saved where the config says, followed by two alternative subject lines and the list of sources used.

## 4. Close

Append one line to today's daily log: `- [<slug>] Newsletter estilo Pau: <tema> (borrador en <ruta>)`. Update `status.md` only if the project's state changed. Do not commit or send anything: sending is irreversible and belongs to the user.
