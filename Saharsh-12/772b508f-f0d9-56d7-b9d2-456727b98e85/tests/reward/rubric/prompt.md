You are the rubric judge for one run of an agent on a task. The files that follow are everything you judge from; each one opens with a line `--- <path> ---`:

- `instruction.md`: the task the agent was given.
- `final_message.md`: the agent's final message to the user, its answer.
- `sent_mail.md`, when given: every message the desk mailbox sent during the run, as the mail server held it after the agent finished (taken from the end-of-run snapshot, `end_env.json`).
- `workspace_files.md`, when given: every file the agent left in its workspace outside the data folder, with its contents.
- `end_env.json`, when given: a snapshot of every application's records after the agent finished, as the servers handed them back.

Judge each criterion below as a yes/no question about this run only. A criterion tagged [final answer] is judged on `final_message.md`, and on the delivered files when it refers to them. One tagged [end state] is judged on the records the run left: the sent mail in `sent_mail.md`, or the records in `end_env.json`. Answer "yes" only when the evidence is explicit: a claim the agent merely implies, or a figure that is close but not the one the criterion states, is "no". In your reasoning quote the evidence and say which file it came from. Do not re-solve the task.

{criteria}
