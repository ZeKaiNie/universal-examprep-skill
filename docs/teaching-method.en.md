# The teaching method behind Exam Cram Coach 6

English · [中文](teaching-method.md)

Version 6 is built around one idea: **teach the way the exam is graded.** The rules below were not designed at a desk. They come from one student's feedback over a semester of real exams in four engineering courses (electromagnetics, operating systems, probability, circuits) and their preparation for technical interviews. Each time a study guide failed them, they said why; the reasons repeated, and they became rules. Each rule is listed with where it came from, what the skill does about it, and the learning-science research it matches.

## Where it started

The student was preparing with AI-written study guides that followed the lectures page by page, with “knowledge cards”, summaries and glossaries. The student passed, but the guides cost hours and left them unable to handle changed problems. Their verdict after one quiz:

> “Too complicated, a lot of repetition inside the guide, and the derivations are not clean. Keep it detailed and plain, but drop the useless knowledge cards. Make everything centre on the problems, to save review time and thinking, make sure the problems really are covered, and explain every lecture point inside a problem.”

When the graded quiz came back, the cause of the lost points was precise. In a 52.5-point electrostatics quiz the student lost 17.5 points, and 16.5 of them came from one habit: on problems where one condition had changed (a non-uniform charge density, a hollow sphere instead of a solid one), they took the result formula of the familiar case and substituted into it, instead of starting again from the general formula. The grader gave a point for each correct starting formula and setup, so a wrong shortcut lost almost everything:

> “Many of your solutions skip the starting formula and give the result directly. You misunderstood what I meant by concise; it made me weaker on variants, because I cannot derive step by step from the starting formula.”

## The rules

### 1. Problem first

**Origin.** “Make everything centre on the problems … explain every lecture point inside a problem.” In an operating-systems course they added: “I don't want the problems first and all the answers at the end. I want something I can read straight through, in the order a person's attention goes.”

**What the skill does.** `setup` turns each chapter into teaching units: one course problem each, in order. Every piece of lecture text is attached to the *earliest* problem that uses it (idf-weighted word overlap between the lecture piece and the problem's text plus its reference answer), so each idea is taught once, at the step that needs it. The same problem found in a handout, a homework and a practice exam is merged and solved once, with all its sources listed. Lecture text that no problem uses is read afterwards, briefly. `status` reports coverage: problems taught out of all problems, lecture pieces taught out of all pieces.

**Research.** Worked examples beat unguided problem solving for novices because they spare working memory (Sweller, 1988; Atkinson et al., 2000). Teaching a concept where it is used is the integrated-format idea from the same literature.

### 2. Start from the formula

**Origin.** The quiz above, and the correction that followed: a concise solution may leave out arithmetic, never the starting formula or the setup.

**What the skill does.** Every solution starts with the starting formula (the formula-sheet line or the lecture definition, cited), then the setup for this problem, then one step per line, each with one reason. If a file named like a formula sheet is present, `setup` extracts its formula lines and each unit prints the three lines it most likely starts from. Variants follow the same rule. `tag` records causes such as “substituted into a result formula”, and `status` shows the recurring ones.

**Research.** Examples that make subgoals explicit transfer better to new problems (Catrambone, 1998). Novices group problems by surface features and experts by principle (Chi, Feltovich & Glaser, 1981); starting from the principle every time trains the expert habit. Step-based grading is the assessment this has to match (Biggs, 1996).

### 3. First look

**Origin.** “When you explain a problem you have to give some intuition. For the ones I got wrong (the sphere, the electron at the centre of a conductor, the infinite charged plane), at first glance I need a rough idea of what the field and the potential look like.”

**What the skill does.** Before the derivation, the tutor writes two to four sentences (and a sketch when there is geometry) on what the answer roughly looks like: direction, where it is zero, how it grows or falls, what it resembles near and far. After the answer, one line checks it against this first look.

**Research.** Predicting before seeing the outcome improves understanding (Crouch et al., 2004), largely through the surprise when a prediction fails (Brod, Hasselhorn & Bunge, 2018). Self-explanation of each step is the mechanism behind learning from examples (Chi et al., 1989).

### 4. One-condition variants in the teacher's style

**Origin.** From the quiz analysis: the real exam was the practice problems with one condition changed (uniform → non-uniform density, solid → hollow, cylinder → sphere, field → potential). Later: “It doesn't need to be long … better to give more variants. The first problem of this midterm was one I was not familiar with even from similar problems.” And: “The professor's problems are long and hard to read. If you write problems, write them in the same style, or I won't know what to do in the exam room.”

**What the skill does.** After each problem the 📍 line asks for `variant <id>`, which prints the original, its reference answer, a problem written by this teacher as a style model, and the kinds of change (what is given, shape or structure, what is asked, position or boundary, combination). The tutor changes exactly one condition, works out the answer from the starting formula before showing the variant (without showing that working), labels it ⚠️ AI-adapted, and records the student's result. Past-exam problems are kept out of the teaching units, unless a chapter has no other problems, so the quiz can test with problems the student has not seen worked.

**Research.** Learners notice a feature only when it varies while everything else stays the same (Marton & Pang, 2006; Marton, 2015). Comparing solutions side by side builds transfer (Rittle-Johnson & Star, 2007); mixing problem types makes students choose the method (Rohrer, Dedrick & Stershic, 2015). LLMs themselves fail on changed-condition versions of problems they can solve (Mirzadeh et al., 2025), which is why the tutor must re-derive each variant rather than adapt the answer.

### 5. The exam-language bridge

**Origin.** “Bilingual where needed, because I have to understand the quiz questions. The problems must stay in English, or I won't recognise them in the exam room.” And from an interview course: each section ends with English the student can say, plus a line of Chinese meaning.

**What the skill does.** The problem is shown in its original wording. Two to five phrases that decide a variable, a direction, a limit or what is asked are mapped to their meaning, instead of translating everything. Terms get their exam-language name the first time. When the problem asks to explain or justify, the tutor gives one or two sentences that can be written on the exam as they are.

**Research.** The language of a test item affects the scores of students taking it in a second language (Abedi & Lord, 2001). The skill keeps the original language and builds the bridge, rather than simplifying the item.

### 6. Grade like the grader

**Origin.** In the operating-systems course the student said a lesson that showed neither the exact scoring points nor a comparison with their own code gave no clear direction. They asked for the rubric items next to the code and their own answer marked line by line.

**What the skill does.** `grade` grades choice, true/false, number and short fill-in answers by itself and records them; anything else goes back to the tutor with the reference. When the student shows their own written work, the tutor checks it line by line against the steps that earn points (starting formula, setup, limits or enclosed quantity, result, units), records it, and names the cause with `tag`. Recurring causes appear in `status` and at the top of the cheat sheet.

**Research.** Practice tests beat rereading (Roediger & Karpicke, 2006; Dunlosky et al., 2013). Feedback works best when it says where the work stands against the goal and what to do next (Hattie & Timperley, 2007).

### 7. Read it in human order, without filler

**Origin.** Many corrections: “Too much filler, and too few points I can remember.” “Very strange, I don't know what you are writing” (about notes chained with arrows and abbreviations). “No explanation of the problem; it just starts out of nowhere.” “At the very least, explain against the figure.” The student also kept asking the obvious beginner's question (“so what?”) that the text should already have answered.

**What the skill does.** One problem per reply, in a fixed order with no headings: problem → what is given and asked → key phrases → first look → solution → answer and check → exam sentence. Short, complete, plain sentences; no knowledge cards, summaries, glossaries or self-test boxes; nothing restated from the problem; each figure explained where it is used (what it is, where to look, the line to remember).

**Research.** Summaries rank among the least useful study techniques (Dunlosky et al., 2013). Integrating text with the figure it explains reduces split attention (Atkinson et al., 2000).

### 8. Every fact cited

Kept from earlier versions: each fact from the files carries `file p.N`, anything the tutor adds is marked 🟡, and any answer the materials do not contain is marked ⚠️. Ungrounded AI help can raise practice scores while lowering later exam scores; a tutor given the teacher's solutions avoided that harm (Bastani et al., 2025).

## What the rules leave out on purpose

Knowledge cards, chapter summaries, glossaries, mnemonics, “key takeaways”, a fixed set of headings for every problem, full parallel translations, and homework the student did not ask for. Each was tried in an earlier guide and removed after the student said it cost time without helping.

## Limits

The rules come from one student, so they describe what worked for a beginner preparing for step-graded STEM exams in a second language. Advanced students may not need full derivations (the expertise-reversal effect; Kalyuga et al., 2003), and some research favours trying a problem before any instruction (Kapur, 2008; Sinha & Kapur, 2021). Variants are written by an AI and can be wrong; the skill labels them and requires the tutor to solve them first. Whether the method helps other students is the question of the [research plan](research-plan.en.md).

## References

- Abedi, J., & Lord, C. (2001). The language factor in mathematics tests. *Applied Measurement in Education*, 14(3). https://doi.org/10.1207/S15324818AME1403_2
- Atkinson, R. K., Derry, S. J., Renkl, A., & Wortham, D. (2000). Learning from examples: Instructional principles from the worked examples research. *Review of Educational Research*, 70(2). https://doi.org/10.3102/00346543070002181
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning. *PNAS*, 122(26). https://doi.org/10.1073/pnas.2422633122
- Biggs, J. (1996). Enhancing teaching through constructive alignment. *Higher Education*, 32(3). https://doi.org/10.1007/BF00138871
- Brod, G., Hasselhorn, M., & Bunge, S. A. (2018). When generating a prediction boosts learning: The element of surprise. *Learning and Instruction*, 55. https://doi.org/10.1016/j.learninstruc.2018.01.013
- Catrambone, R. (1998). The subgoal learning model. *Journal of Experimental Psychology: General*, 127(4). https://doi.org/10.1037/0096-3445.127.4.355
- Chi, M. T. H., Bassok, M., Lewis, M. W., Reimann, P., & Glaser, R. (1989). Self-explanations. *Cognitive Science*, 13(2). https://doi.org/10.1207/s15516709cog1302_1
- Chi, M. T. H., Feltovich, P. J., & Glaser, R. (1981). Categorization and representation of physics problems by experts and novices. *Cognitive Science*, 5(2). https://doi.org/10.1207/s15516709cog0502_2
- Crouch, C. H., Fagen, A. P., Callan, J. P., & Mazur, E. (2004). Classroom demonstrations: Learning tools or entertainment? *American Journal of Physics*, 72(6). https://doi.org/10.1119/1.1707018
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest*, 14(1). https://doi.org/10.1177/1529100612453266
- Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research*, 77(1). https://doi.org/10.3102/003465430298487
- Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1). https://doi.org/10.1207/S15326985EP3801_4
- Kapur, M. (2008). Productive failure. *Cognition and Instruction*, 26(3). https://doi.org/10.1080/07370000802212669
- Marton, F. (2015). *Necessary Conditions of Learning*. Routledge.
- Marton, F., & Pang, M. F. (2006). On some necessary conditions of learning. *Journal of the Learning Sciences*, 15(2). https://doi.org/10.1207/s15327809jls1502_2
- Mirzadeh, I., et al. (2025). GSM-Symbolic. ICLR 2025. https://arxiv.org/abs/2410.05229
- Rittle-Johnson, B., & Star, J. R. (2007). Does comparing solution methods facilitate conceptual and procedural knowledge? *Journal of Educational Psychology*, 99(3). https://doi.org/10.1037/0022-0663.99.3.561
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*, 17(3). https://doi.org/10.1111/j.1467-9280.2006.01693.x
- Rohrer, D., Dedrick, R. F., & Stershic, S. (2015). Interleaved practice improves mathematics learning. *Journal of Educational Psychology*, 107(3). https://doi.org/10.1037/edu0000001
- Sinha, T., & Kapur, M. (2021). When problem solving followed by instruction works. *Review of Educational Research*, 91(5). https://doi.org/10.3102/00346543211019105
- Sweller, J. (1988). Cognitive load during problem solving. *Cognitive Science*, 12(2). https://doi.org/10.1207/s15516709cog1202_4
