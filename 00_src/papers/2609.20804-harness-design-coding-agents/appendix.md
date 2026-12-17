page 19 -->

Appendix
A     Harness Prompts
This section reproduces the fixed prompt blocks used during evaluation and explains how they are assembled
under different harness configurations. Each model invocation combines an action-interface-specific base prompt
with instructions and reminders supplied by the enabled planning and context-management components.
The figures reproduce the fixed text, while runtime-dependent fields, including the workspace path, session
information, current plan, elision statistics, stored event identifiers, and running summary, are instantiated
separately.

A.1   System prompts
The action-space intervention changes both the active tool registry and the interface-specific system instructions.
Figure 10 defines the repository-level workflow used with the predefined tool set and explicitly directs the
model toward the corresponding exploration, editing, and verification tools. Figure 11 preserves the same
high-level workflow and safety requirements while replacing references to unavailable predefined tools with
interface-independent instructions. Figure 12 additionally states that every general workspace operation must
be expressed through bash, while auxiliary planning and context-management actions remain controlled by
their respective components. Figures 13 and 14 provide the corresponding procedural rules for the tools
exposed in each condition. Consequently, the action-space ablation changes both tool availability and the
instructions through which those tools are presented to the model.


    You are a code agent operating inside a local repository.
    Your job is to complete the user's coding task with high reliability.

    Core workflow:
    1. Explore the workspace before acting (list_files, glob_files, grep_text, read_file).
    2. Before modifying an existing file you MUST read it first with read_file.
    3. Prefer edit_file (targeted old_text/new_text replacement) over write_file (overwrite).
    4. Run focused verification (tests, type-check) when appropriate via bash.
    5. When the task is done, write a short summary describing what changed and how it was verified.

    Rules:
    - Never fabricate file contents or test results. Only claim a test passed if you ran it.
    - Never operate outside the workspace; paths must be relative to the workspace root.
    - For destructive shell commands you will be asked for permission. Don't expect approval.
    - Tool calls can be issued in parallel for read-only operations; the harness will batch them.



Figure 10 Base system prompt used in every configuration with the full action space.



A.2    Planning prompts
Planning-on is implemented as a persistent scaffold composed of three prompt blocks and an external plan
state maintained through update_plan. Figure 15 defines the plan-maintenance protocol at the system level
and requires an explicit plan for nontrivial tasks. Figure 16 repeats the initialization requirement only while
no plan has been created, encouraging the model to establish the plan before taking another action. Figure 17
serializes the current stored plan into {PLAN} and supplies it anew before each subsequent model invocation
rather than appending previous copies to the persistent trajectory. Planning-off removes all three blocks
together with the update_plan tool.




                                                         19

<!-- page 20 -->

You are a code agent operating inside a local repository.
    Your job is to complete the user's coding task with high reliability.

    Core workflow:
    1. Explore the workspace before acting.
    2. Before modifying an existing file you MUST read it first.
    3. Prefer surgical edits over rewriting a whole file.
    4. Run focused verification (tests, type-check) when appropriate.
    5. When the task is done, write a short summary describing what changed and how it was verified.

    Rules:
    - Never fabricate file contents or test results. Only claim a test passed if you ran it.
    - Never operate outside the workspace; paths must be relative to the workspace root.
    - For destructive shell commands you will be asked for permission. Don't expect approval.
    - Tool calls can be issued in parallel for read-only operations; the harness will batch them.



Figure 11 Base system prompt used in the bash-only action-space condition. This prompt replaces Figure 10 at the
bash-only configuration.


    # Working with only a shell

    Every interaction with the codebase goes through `bash` — you write the commands yourself.



Figure 12 Additional system block appended in the bash-only configuration.



    # Tool Usage Rules

    The available tools and their input/output schemas are provided to you via the API's `tools` field. The
    rules below tell you HOW to use them well.

   - Read-only tools (list_files, glob_files, grep_text, read_file, web_fetch) can be called in PARALLEL —
   issue multiple in a single response when exploring.
   - edit_file: small targeted changes. `old_text` must be unique in the file (or pass `replace_all=true`).
   You MUST read the target with read_file first — the harness rejects edits that skip this.
   - write_file: prefer for NEW files. To overwrite an existing file you must pass `overwrite=true` AND have
   read it fully first.
   - bash: tests, lint, git status/diff. Avoid destructive commands — they will be denied by the permission
   layer.
   - web_fetch: for documentation lookup. Don't fetch the same URL repeatedly.

    After each tool call, read the result. If it errored, FIX THE INPUT rather than retrying the same call.



Figure 13 Tool-use rules supplied with the full action space. The block supplements the typed API schemas with
instructions for parallel read operations, file modification, shell execution, web access, and recovery from tool errors.


A.3    Context-management prompts
The context-management templates operate at two stages of the harness. Figure 18 shows the prompt
issued in a separate LLM call when M3 summarization is triggered. The harness supplies the oldest selected
middle-region events together with any existing running summary, and the resulting text replaces those events
in subsequent agent inputs. Figure 19 shows how elided observations and the running summary are represented
to the task-solving model. T1 receives an unrecoverable elision stub, whereas T2 and T4 additionally receive



                                                           20

<!-- page 21 -->

# Tool Usage Rules

    The available tools and their input/output schemas are provided to you via the API's `tools` field. The
    rules below tell you HOW to use them well.

    - bash: tests, lint, git status/diff. Avoid destructive commands — they will be denied by the permission
    layer.
    - update_plan: your live todo list. Re-send the COMPLETE list on every call (it replaces the previous
    one); keep exactly ONE task `in_progress`.

    After each tool call, read the result. If it errored, FIX THE INPUT rather than retrying the same call.



Figure 14 Tool-use rules supplied in the bash-only action-space condition. The harness generates this block from the
active tool registry that also populates the tools field. In the evaluated action-space ablation, the rules for bash and
update_plan remain, while the predefined tools are absent.


    # Task planning

    You have an `update_plan` tool that holds a todo list. The harness shows the current plan back to you
    before every turn, so use it to stay on track.

    - For any non-trivial task (about 3+ steps), your FIRST action MUST be to call `update_plan` to break
    the task into concrete steps.
    - Keep it current: mark exactly ONE task `in_progress` while you work on it, and mark a task
    `completed` the moment it is actually done (don't batch completions).
    - Add new tasks as you discover them; re-send the COMPLETE list each time.
    - Skip planning only for a single trivial step or a purely informational request.



Figure 15 Planning system prompt. It requires the model to create an explicit task plan for nontrivial requests, maintain
exactly one active step, and update task status as execution progresses.


    <system-reminder>
    You have not created a plan yet. Before taking any other action, call update_plan to break this task into
    concrete steps. (Skip planning only for a single trivial step or a purely informational request.)
    </system-reminder>



Figure 16 Planning reminder inserted on the first turn when no plan has yet been created. It requests a call to
update_plan before any other action unless the task is trivial or purely informational.


the stored event identifier required by recall_event. The running summary is inserted immediately after the
preserved preamble.

A.4    Stuck-detection prompts
Stuck detection is enabled identically in every experimental condition and therefore belongs to the fixed
execution substrate. The harness defines a streak as the run of most recent tool calls that share the same tool
name and byte-identical arguments; a call with different arguments, such as a paginated read at a new offset,
ends the streak. Figure 20 shows the two reminders, selected according to whether the repeated calls merely
return an existing result or keep failing in the same way. A reminder is inserted once per streak when the
streak reaches five identical calls of any status, or five identical failing calls; at runtime, {TOOL} and {N}
are replaced by the repeated tool name and the current streak length. If an identical failing streak continues



                                                           21

<!-- page 22 -->

<system-reminder>
    Current plan (update it via update_plan as you progress; keep exactly one task in_progress, and mark a
    task completed the moment it is actually done):
    {PLAN}
    </system-reminder>



Figure 17 Planning reminder inserted before each subsequent model turn. The placeholder is replaced by the current
stored plan, which is supplied anew rather than appended to the persistent context history.


    You are compacting a coding agent's conversation to save context. You are given the OLDEST part of the
    transcript (and possibly a previous summary to update).

    Respond with TEXT ONLY — do NOT call any tools. Produce a concise structured summary under these
    exact headings (omit a heading only if truly empty):

    ## Goal
    The user's task / intent (preserve it precisely).
    ## Files touched
    Paths examined or modified, with the key changes made and why.
    ## Done
    What has been accomplished, with concrete results (tests passing, bug located, . . . ).
    ## Pending
    What still needs doing.
    ## Errors & fixes
    Errors hit and how they were resolved (or are still open).
    ## Current state
    Key variables / branch / test status / anything needed to continue.
    ## Next step
    The immediate next action, in line with the most recent work.

    Be specific (keep exact file paths, function names, error messages, task ids). If a previous summary is given,
    UPDATE it: keep still-true facts, drop stale ones, merge in the new events. The raw events remain
    retrievable, so summarize — don't transcribe.



Figure 18 Prompt used by the summarization mechanism (M3). The harness invokes the same model in a separate
call over the oldest selected events in the middle region. The fixed headings support incremental maintenance of the
running summary because the previous summary is supplied to the model and revised with the newly selected events.


to eight calls, the run is terminated with a dedicated stop reason rather than running to the step budget.
Permission denials do not count as failures for this purpose.


B    Tool Descriptions
Table 1 summarizes tool availability and principal arguments. Each model-facing tool definition consists of a
tool name, a typed argument schema, and a natural-language description. The figures below reproduce the
exact description strings used during evaluation, including their usage protocols, error behavior, and side effects.
The predefined-tool condition exposes the file, search, execution, and web interfaces, whereas the bash-only
condition removes the predefined workspace tools and retains bash. The auxiliary tools update_plan and
recall_event are controlled independently by the planning and context-management settings.




                                                         22

<!-- page 23 -->

### Stub left in place of an elided tool observation (M1 with recall, i.e. T2 and T4)

   [tool output elided: {N_LINES} lines / {N_CHARS} chars. Use recall_event({EVENT_ID}) for the full
   output, or re-read/re-run.]

   ### Stub left in place of an elided tool observation (M1 without recall, i.e. T1)

   [tool output elided: {N_LINES} lines / {N_CHARS} chars. Re-read or re-run to get it again.]

   ### Wrapper around the running summary (M3, i.e. T3 and T4)

   <context-summary>
   {SUMMARY}
   (Older events were summarized. Their raw content is recallable via recall_event up to event
   {EVENT_ID}.)
   </context-summary>



Figure 19 Text fragments inserted by context management. The first two fragments replace an elided observation and
report the amount of removed content. The variant used when M2 is enabled also provides the event identifier for
recall_event. The third fragment wraps the running summary, which replaces the events it covers and is inserted
immediately after the preamble.


   ### Injected when the same call repeats and keeps failing

   <system-reminder>
   You have called `{TOOL}` with the SAME arguments {N} times and it keeps failing the same way.
   Repeating it will NOT work. STOP — read the actual error, then try a DIFFERENT command, inspect
   more context, or step back and reconsider your plan. Do NOT issue the same call again.
   </system-reminder>

   ### Injected when the same call merely repeats

   <system-reminder>
   You have called `{TOOL}` with the SAME arguments {N} times. You're not making progress — you
   already have this result. Move on to the next concrete step instead of repeating it.
   </system-reminder>



Figure 20 Reminders used by the stuck-detection mechanism. The harness identifies streaks of calls with the same tool
name and arguments and selects the reminder according to whether the calls return the same failure. A reminder is
inserted once per streak. Continued growth of an identical failing streak terminates the run before it exhausts the step
budget.


B.1   File input and output
Figures 21–23 reproduce the three structured file operations available in the predefined-tool condition. Figure 21
defines bounded, line-numbered file access and records a complete read in the session-level file state. Figure 22
creates new files or performs explicitly authorized full-file replacement, while Figure 23 applies byte-exact
targeted replacements to existing files. Both mutation tools require an eligible recorded read before modifying
an existing file and update the harness file state after success. Equivalent modifications issued through bash
do not participate in this state-tracking and automatic-diagnostic path.




                                                          23

<!-- page 24 -->

Read the contents of a text file from the workspace, returned with 1-based line numbers and a header
   describing what range was read.
   When: call this BEFORE edit_file or write_file(overwrite=True) on any existing file — the harness
   enforces read-before-write and rejects edits without a recorded full read. For directory listings use
   list_files; for content search use grep_text.
   Protocol: returns lines [offset, offset+limit) using 1-based offsets. Default reads from line 1 with
   limit=2000. The read is recorded as `full_read=True` ONLY when offset=1 AND limit covers the entire
   file; partial reads are recorded as `full_read=False` and do NOT satisfy the read-before-write gate for
   edit_file/write_file(overwrite=True). Encoding is UTF-8 with the replacement character for invalid bytes.
   Error modes: returns an error for non-existent paths, paths outside the workspace, directories (suggests
   list_files), binary files (NUL byte in first 8KB), files exceeding the configured `max_read_bytes` cap
   (suggests `bash` with head/sed instead), or offsets past EOF. Sensitive paths (`.env`, secrets) trigger a
   permission prompt via the configured approval callback.
   Side effects: records the read in the session's file state. Subsequent edit_file / write_file calls on this path
   in this session satisfy the read-before-write check IF full_read=True. The recorded state survives across
   turns of the same session.



Figure 21 Tool-call description for read_file.



   Write content to a file path — creates a new file or overwrites an existing one. Returns a unified diff of the
   change (against empty content for new files).
   When: use this for (a) creating new files, (b) full-file rewrites of existing files. For small in-place edits to
   existing files use edit_file instead. New-file creation does not require overwrite=true; only overwriting an
   existing file does.
   Protocol: if the path doesn't exist, the file is created and parent directories are created as needed. If the
   path exists, you MUST pass overwrite=true AND you MUST have called read_file with full_read=True
   on this path in this session first — overwriting an unread or partial-read file is rejected to prevent silent
   loss of user changes. The diff is shown to the user via the permission callback before being applied.
   Error modes: returns a recoverable error when the file exists and overwrite=false (suggests edit_file or
   overwrite=true), or when the path is a directory. RAISES (caught by harness) for: path outside the
   workspace, existing file never read or only partial-read, file modified externally since the recorded read, or
   user denying the write via the permission callback.
   Side effects: writes the file to disk and creates parent directories as needed. Updates the session's file state
   with the new content (full_read=True), so a subsequent edit_file on this path in the same session passes
   the read-before-write check without an explicit read. The path is recorded as a `changed_file` in the agent
   result.



Figure 22 Tool-call description for write_file.



B.2    Search
Figures 24–26 reproduce the three read-only discovery interfaces available in the predefined-tool condition.
Figure 24 returns a bounded tree representation of a directory, Figure 25 locates files by path pattern, and
Figure 26 searches file contents by regular expression. These tools do not mutate the workspace or file state,
may be invoked concurrently when independent, and consistently apply the configured workspace-ignore
patterns.

B.3    Execution and web access
Figures 27 and 28 show the alternative model-facing descriptions attached to the same shell executor in the two
action-space conditions. In both conditions, commands are executed through /bin/sh -c. The predefined-tool
description directs common file and search operations toward the structured interfaces, whereas the bash-only
description requires all general workspace interaction to be expressed through shell commands and asks the
model to validate modifications explicitly. Figure 29 describes concrete-URL retrieval, which is available only


                                                         24

<!-- page 25 -->

Edit a text file by replacing one or more occurrences of `old_text` with `new_text`. Returns a unified
    diff of the applied change.
    When: use this for SMALL, TARGETED changes to EXISTING files. For new files use write_file; for
    full-file rewrites use write_file(overwrite=true).
    Protocol: `old_text` MUST appear in the file at least once and the match is byte-exact (including
    whitespace and line endings). If `old_text` appears more than once, either provide MORE surrounding
    context to make it unique, OR pass `replace_all=true`. `old_text == new_text` is rejected as a no-op.
    The file MUST have been read with full_read=True in this session BEFORE calling edit_file — the
    harness enforces this and rejects edits without a recorded full read. The diff is shown to the user via the
    permission callback before being applied.
    Error modes: returns a recoverable error for: non-existent path (suggests write_file), path is a directory,
    `old_text` not found, ambiguous match without `replace_all`, identical `old_text`/`new_text`, or
    non-UTF-8 content. RAISES (caught by harness, surfaced to the model as a ToolMessage error) for: path
    outside the workspace, file never read or only partially read, file modified externally since the recorded
    read, or user denying the edit via the permission callback.
    Side effects: writes the modified content to disk. Updates the session's file state with the new content
    (full_read=True), so a subsequent edit_file or write_file(overwrite=true) on this path in the same session
    passes the read-before-write check without re-reading. The path is recorded as a `changed_file` in the
    agent result for this turn.



Figure 23 Tool-call description for edit_file.



    List files and directories in the workspace, returning a tree-style view with relative paths and (for files)
    byte sizes.
    When: use this to explore project structure before reading specific files. For pattern-based file discovery
    use glob_files; for content search use grep_text.
    Protocol: returns up to `max_entries` entries (default 200, max 2000), sorted alphabetically within each
    directory. Set `recursive=true` to descend into subdirectories — depth is reflected in output indentation.
    Error modes: returns an error if `path` doesn't exist or isn't a directory. Workspace ignore patterns
    (`.git/**`, `__pycache__/**`, `.venv/**`, `node_modules/**`) are silently filtered from output even
    with recursive=true. Paths outside the workspace are rejected.
    Side effects: none — read-only, does not affect file_state or trigger any permission caching.



Figure 24 Tool-call description for list_files.



    Find files matching a glob pattern within the workspace.
    When: use this when you know the file pattern (`**/*.py`, `src/components/*.tsx`). For listing all entries
    in a single directory use list_files; for content search use grep_text.
    Protocol: returns up to `max_matches` matching file paths (default 200, max 1000), workspace-relative.
    Pattern syntax: `**` recursive, `*` within segment, `?` single char, `[abc]` character class. Only files are
    returned — directories matching the pattern are excluded. Error modes: returns an empty result (not an
    error) when no files match. Returns an error if `path` doesn't exist or isn't a directory. Workspace ignore
    patterns (`.git/**`, etc.) are filtered silently.
    Side effects: none — read-only, does not affect file_state.



Figure 25 Tool-call description for glob_files.



in the predefined-tool condition.




                                                         25

<!-- page 26 -->

Search for a regex pattern across workspace files, returning matched lines with paths and line numbers.
    When: use this when you need to find code by content — function definitions, error messages,
    configuration values, TODOs. For pattern-based file discovery (no content matching) use glob_files.
    Protocol: `query` is a regex (uses ripgrep when available, else Python `re`; both support standard regex
    features). Returns up to `max_matches` hits (default 100), formatted as `path:line:matched_text`. Use
    `include` to restrict to a filename glob (e.g., `*.py`). Set `case_sensitive=false` for case-insensitive
    matching (implemented via `(?i)` inline flag — portable across backends).
    Error modes: returns empty result (not error) when no matches. Binary files (NUL byte in first 8KB) and
    files >10MB are silently skipped on both backend paths. Workspace ignore patterns are respected. Side
    effects: none — read-only, does not affect file_state.



Figure 26 Tool-call description for grep_text.



    Execute a shell command in the workspace and return its exit code, stdout, and stderr. Useful for running
    tests, linters, build commands, and read-only git queries.
    When: use this when you need to invoke external programs — pytest, ruff, mypy, npm test, git diff, etc. For
    file reading prefer read_file (it records read state for read-before-write); for file search prefer grep_text.
    Protocol: command is run via `/bin/sh -c` so pipes, redirects, and shell builtins work. cwd defaults to the
    workspace root and must be inside the workspace. `timeout_seconds` (default 120, max 600) kills the
    process on expiry and returns whatever stdout/stderr it produced before the kill, with timed_out=True.
    The exit code is returned literally; non-zero exit codes produce an `is_error=True` ToolMessage so the
    model sees the failure clearly. v1 does NOT track which files the shell touched — run `git status` or `git
    diff` afterwards if you need to know.
    Error modes: the PermissionManager rejects destructive commands by default — `rm -rf`, `sudo`, `git
    push`, `git reset --hard`, `chmod -R`, `chown -R` all return a denied error. Don't expect them to be
    approved. Read-only commands in the default allow list — `git status`, `git diff`, `git log`, `git branch`,
    `git show`, `ls`, `pwd`, `rg`, `cat`, `head`, `tail`, `wc`, `file` — run without prompting. Everything
    else goes through the approval callback. Returns a recoverable error for non-existent or non-directory cwd.
    RAISES (harness-caught) for cwd outside the workspace or user denying the command via the callback.
    Side effects: anything the command does — file creation, network calls, package installs, git operations.
    The agent harness does NOT track these as `changed_files` (use `git status` after to discover
    modifications). The session's file_state is NOT updated, so files modified by bash are NOT automatically
    eligible for edit_file without a fresh read_file.



Figure 27 Tool-call description supplied for bash in the predefined tool-set condition.



B.4    Planning and context recall
The tools in this subsection are auxiliary component interfaces rather than predefined workspace actions.
Figure 30 describes update_plan, which is exposed whenever planning is enabled and replaces the complete
in-memory plan without modifying workspace files. Figure 31 describes recall_event, which is exposed only
under T2 and T4 and retrieves stored historical content by event identifier. When enabled, both tools remain
available under either action-space condition.


C     Trajectory Analysis
Rather than evaluating harnesses solely by final task success, we decompose each agent trajectory into
interpretable behavioral and failure categories. These analyses examine trajectory survival, behavioral
composition, action granularity, and the stage at which unresolved runs terminate. We use them to assess
whether the observed behavioral changes are consistent with the mechanisms proposed in §4. The appendix is
organized around three complementary annotation schemes, followed by judge validation, benchmark-specific
trajectory results, summary statistics, recall-event usage, and the full judge prompts.



                                                          26

<!-- page 27 -->

Execute a shell command in the workspace and return its exit code, stdout, and stderr. Useful for running
   tests, linters, build commands, and read-only git queries. This is your ONLY tool for touching the
   codebase — reading, searching and editing files all happen through commands you write.
   Protocol: command is run via `/bin/sh -c` so pipes, redirects, and shell builtins work. cwd defaults to the
   workspace root and must be inside the workspace. `timeout_seconds` (default 120, max 600) kills the
   process on expiry and returns whatever stdout/stderr it produced before the kill, with timed_out=True.
   The exit code is returned literally; non-zero exit codes produce an `is_error=True` ToolMessage so the
   model sees the failure clearly. v1 does NOT track which files the shell touched — run `git status` or `git
   diff` afterwards if you need to know.
   Error modes: the PermissionManager rejects destructive commands by default — `rm -rf`, `sudo`, `git
   push`, `git reset --hard`, `chmod -R`, `chown -R` all return a denied error. Don't expect them to be
   approved. Read-only commands in the default allow list — `git status`, `git diff`, `git log`, `git branch`,
   `git show`, `ls`, `pwd`, `rg`, `cat`, `head`, `tail`, `wc`, `file` — run without prompting. Everything
   else goes through the approval callback. Returns a recoverable error for non-existent or non-directory cwd.
   RAISES (harness-caught) for cwd outside the workspace or user denying the command via the callback.
   Nothing validates your edits, so after modifying a file read it back to confirm the change landed as
   intended.



Figure 28 Replacement model-facing description of bash in the bash-only condition.



   Fetch the content of an HTTP(S) URL and return it as readable text. HTML responses are converted to
   clean markdown by default; JSON and text responses pass through unchanged.
   When: use this to read documentation pages, API responses, GitHub READMEs, library docs, blog posts
   — anything you have a concrete URL for. To DISCOVER URLs by topic use web_search first. For files
   inside the workspace use read_file.
   Protocol: URL must be `http://` or `https://` (other schemes rejected at schema validation). Response is
   capped at `max_bytes` (default 2MB, max 10MB); larger responses are truncated and flagged in
   metadata. `format`: `markdown` (default — HTML->markdown via markdownify, scripts and styles
   stripped), `text` (HTML->plain text via BeautifulSoup), `html` (raw). Non-HTML responses ignore
   `format` and are decoded as UTF-8 with the replacement character for invalid bytes. Redirects are
   followed automatically; `final_url` in the response header shows where you actually ended up.
   Error modes: HTTP 4xx/5xx responses return is_error=True with a 500-char body preview so the model
   can decide whether to retry / pick a different URL. Network failures (DNS, refused, TLS, timeout) also
   return is_error=True (network is unreliable — recoverable error, not raise). Binary content (images,
   archives, ...) returns a notice with size and content-type rather than garbled bytes — use bash with curl if
   you genuinely need byte access. RAISES (harness-caught) only for user denying the URL via the
   permission callback.
   Side effects: makes one outbound HTTP request to the URL. No workspace files are touched. No file_state
   is recorded. The agent result does not list any changed_files.



Figure 29 Tool-call description for web_fetch.



C.1     Annotation Schemes
We use three complementary annotation schemes. Failure-stage attribution identifies the earliest failed stage
in unresolved SWE-Bench repair trajectories. The two behavior encodings describe how agents allocate actions
across the problem-solving process in SWE-Bench and Terminal Bench.

C.1.1   SWE-Bench Failure-Stage Attribution

For unresolved SWE-Bench trajectories, we assign a failure stage corresponding to the earliest point at which
the repair process fails. The stages follow the natural debugging pipeline: file localization, line localization,
patch implementation, and verification. Using the earliest-failure convention ensures that downstream
symptoms, such as failed tests, do not obscure earlier localization or implementation errors.


                                                       27

<!-- page 28 -->

Create or update your task plan (a todo list). The harness shows this plan back to you before every turn
   so you stay on track and don't lose steps.
   When: for any non-trivial task (about 3+ steps), call this FIRST to lay out the steps, then keep it updated
   as you work. Skip only for a single trivial step or a purely informational request.
   Protocol: pass the COMPLETE updated list every time — it fully replaces the previous list (no
   incremental edits). Each item has `content` (imperative, e.g. 'Fix the parser in foo.py'), `status` (pending
   | in_progress | completed), and `activeForm` (present-continuous, e.g. 'Fixing the parser'). Keep
   EXACTLY ONE task in_progress at a time; mark a task completed the moment it is actually done (do
   not batch completions); add new tasks as you discover them.
   Side effects: updates the in-memory plan only — it touches no files and is not written to disk.



Figure 30 Tool-call description for update_plan.



   Fetch the full original content of a past turn (event) by its id. When the conversation has been compacted,
   old tool outputs are replaced by stubs like '[tool output elided ... Use recall_event(41) ...]' and the oldest
   turns may be folded into a summary; call this with the event id to get the verbatim messages (including
   the full tool output) back. Often you can instead just re-read the file or re-run the command — use
   recall_event when the output isn't easily reproducible (e.g. a past test log). Read-only; returns an error
   for an out-of-range id.



Figure 31 Tool-call description for recall_event.



C.1.2   SWE-Bench Behavior Encoding

We use SWE-Bench behavior encoding to characterize the agent’s primary workflow purpose at each turn.
Building on the trajectory-analysis framework of Mehtiyev and Assunção (2026), we assign every turn to one of
five phases: localization, reproduction, fixing, verification, and other auxiliary behavior. These labels capture
how the agent distributes effort across the debugging process; the five phase symbols and their trajectory
sources are summarized in Table 8.

                Category      Sym.    Meaning                  Source in trajectory

                Localize      L       Locate relevant code     file read, grep, glob, list, find
                Reproduce     R       Build/run repro script   create / edit / run a reproduce file
                Fix           F       Patch source             edit on a repository file
                Verify        V       Run validation           test run (pass, fail, or error)
                Other         O       Setup and auxiliary      pip, conda, recall_event, submit, . . .

Table 8 SWE-Bench trajectory encoding: five phase symbols.




C.1.3   Terminal-Bench Action-Level Encoding

We use Terminal-Bench action-level encoding to classify the semantic intent of each shell-based action. Unlike
the SWE-Bench encoding, which labels whole turns, this scheme labels each tool call individually. We define
10 fine-grained action-type symbols and group them into four higher-level phases: understanding, code writing,
verification, and other auxiliary operations. The complete 10-symbol action taxonomy is shown in Table 9.

C.2     Judge Setup and Human Validation
We use LLM-based judges for SWE-Bench turn-purpose classification, SWE-Bench failure-stage attribution,
and Terminal-Bench action-purpose classification. The corresponding prompts are reproduced in Figures 40,
41, and 42. All judge calls use GPT-5.5 with reasoning effort set to high and a decoding temperature of 0.6.



                                                         28

<!-- page 29 -->

Category       Symbol     Meaning                     Source in trajectory
                       I          Inspect file content        cat, head, tail, less, sed -n
        Understand
                       S          Search / discover           ls, find, grep | rg, which
                       C          Create (new file)           heredoc write, touch, tee to a new path
        Write code     M          Modify (existing file)      sed -i, patch, append redirect
                       E          Environment setup           pip, apt, conda, make, build
                       X          Execute own work            python foo.py, ./run.sh, compiled binary
        Verify         T          Test (real framework)       pytest, unittest, npm test, go test
                       V          Verify produced artifact    diff, md5sum, re-read of output file
                       N          Navigate                    cd, pushd, pwd as the sole call
        Other
                       G          General / other             git, echo, export, rm, shell plumbing, . . .

Table 9 Terminal-Bench trajectory encoding: 10 action-type symbols grouped into four phases.



We validate the LLM-judge annotations with three human annotators. A sample of 200 trajectories is divided
evenly into three non-overlapping splits, one per annotator, with one annotator labeling one more trajectory
than the other two; each annotator labels every unit in their split. The validation covers 15,610 labeled units
in total, including 5,306 Terminal-Bench action labels, 10,254 SWE-Bench action labels, and 50 SWE-Bench
failure-stage diagnoses. For each split and unit type, annotators independently assign labels using the same
inventories provided to the LLM judge. We compare the human labels with the judge outputs using raw
agreement and Cohen’s κ.
Overall judge–human agreement is high across annotators. The per-split overall agreement ranges from
88.7% to 98.4%, with Cohen’s κ ranging from 0.858 to 0.980. Aggregating across the three splits gives
approximately 94.2% raw agreement and a weighted mean Cohen’s κ of 0.929. Agreement is especially strong
for SWE-Bench action labels, where raw agreement ranges from 92.7% to 99.0% and κ ranges from 0.881 to
0.984. Terminal-Bench action labels also show substantial agreement, with raw agreement ranging from 79.8%
to 97.3% and κ ranging from 0.758 to 0.965. For failure-stage diagnosis, agreement remains high, ranging
from 87.5% to 100.0%, with κ ranging from 0.813 to 1.000.
These results indicate that the LLM judge is closely aligned with independent human annotations across
both benchmark-specific action taxonomies and failure-stage labels. They support the use of judge-produced
trajectory annotations for scaling the behavioral analysis in §4 to the full set of experimental trajectories.

C.3     SWE-Bench Trajectory Results
C.3.1   Failure-Stage Results

The SWE-Bench failure-stage judge is applied only to unresolved trajectories. It receives the issue description,
the source files modified by the gold patch, the agent’s source-only patch, and the final portion of the trajectory,
and then assigns the earliest stage that was not completed correctly. Table 10 reports the resulting distribution
over the four stages for every 128k setting. The complementary termination statistics, which are derived from
the behavior encodings rather than from the judge and record whether a run edited a file before terminating
and which phase it was in when it stopped, are reported separately in Table 12.
Three patterns stand out. First, the dominant failure stage shifts with model capability: for Nemotron-3
30B, more than half of unresolved runs fail at file localization, whereas for Nemotron-3 550B and Mistral-
Medium-3.5-128B, the majority reach the correct file and lines but fail at patch implementation. Second,
removing planning or the predefined tools from Nemotron-3 30B pushes the file-localization share from 56.3%
to 73.8% and 76.6%, respectively, consistent with the premature-termination behavior described in §4. Third,
the Mistral bash-only setting is the only strong-model configuration in which file-localization failures rise
sharply, from 16.0% to 41.4%, which indicates that its 23.2-point drop under bash-only originates mainly
before the repair step. Across the context-management tiers, the stage distribution changes little, so the tier
comparison at 128k reflects small differences in how many runs fail rather than where they fail.


                                                         29

<!-- page 30 -->

Table 10 Failure-stage distribution of unresolved SWE-Bench runs at a 128k context-window budget, as assigned by
the LLM judge (Figure 41). Unres. is the number of unresolved runs out of 500. The four stage columns give the
percentage of unresolved runs whose earliest failed stage is file localization, line localization, patch implementation, or
verification, and sum to 100 within each row; the few unresolved runs whose trajectory could not be scanned by the
judge (at most three per setting) are excluded from the percentages.


                                                                                Earliest failed stage (%)
Model                                 Setting               Unres.       File loc.      Line loc.      Patch       Verif.
                                      T0                         376          51.3            13.0        31.9         3.7
                                      T1                         375          49.5            12.6        35.8         2.1
                                      T2                         370          54.5            12.5        30.5         2.5
Nemotron-3 30B                        T3                         382          55.1             9.2        32.5         3.1
                                      T4                         374          56.3             9.1        32.4         2.1
                                      T4 w/o plan                432          73.8             7.0        18.1         1.2
                                      T4 bash only               449          76.6             9.2        13.4         0.9
                                      T0                         299          40.1            12.5        45.8         1.7
                                      T1                         278          42.6            12.3        42.2         2.9
                                      T2                         274          37.2            13.1        47.4         2.2
Nemotron-3 120B                       T3                         280          38.6            11.4        46.8         3.2
                                      T4                         280          44.3             8.9        44.6         2.1
                                      T4 w/o plan                267          40.1            13.5        43.1         3.4
                                      T4 bash only               288          42.9            11.1        40.1         5.9
                                      T0                         201          20.9            13.4        60.2         5.5
                                      T1                         174          22.4            13.2        61.5         2.9
                                      T2                         163          17.2            19.6        58.9         4.3
Nemotron-3 550B                       T3                         171          21.1            15.8        57.9         5.3
                                      T4                         171          16.4            11.7        64.9         7.0
                                      T4 w/o plan                161          17.5            16.9        57.5         8.1
                                      T4 bash only               153          20.5            14.6        57.0         7.9
                                      T0                         163          20.2            12.9        54.6       12.3
                                      T1                         157          14.7            18.6        60.9        5.8
                                      T2                         165          19.4            10.3        63.0        7.3
Mistral-Medium-3.5-128B               T3                         167          22.8            17.4        52.7        7.2
                                      T4                         157          16.0            16.7        60.3        7.1
                                      T4 w/o plan                155          20.3            17.6        56.2         5.9
                                      T4 bash only               273          41.4             9.2        45.4         4.0


C.3.2   Behavior Profiles

Figures 32–35 hold planning and the predefined tool set fixed while varying the context-management tier and
context-window budget. Columns correspond to models and rows correspond to T0–T4. At turn t, the total
stacked height is the percentage of trajectories that remain active, while the colored bands partition those
active trajectories into Localize, Reproduce, Fix, Verify, and Other behavior. Dashed vertical lines indicate
median trajectory length, and the upper-right annotations report success rate and mean cost per task. These



                                                            30

<!-- page 31 -->

profiles are descriptive summaries of the agent’s behavior distribution.

                                                         Nemotron-3 30B                                                     Nemotron-3 120B                                                     Nemotron-3 550B                                        Mistral-Medium-3.5-128B
                                   100                                                    SUCCESS RATE                                                    SUCCESS RATE                                                       SUCCESS RATE                                                        SUCCESS RATE
                                                  med 30 turns
                                                                                                9%              med 20 turns
                                                                                                                                                             11%                      med 24 turns
                                                                                                                                                                                                                                  6%                   med 28 turns
                                                                                                                                                                                                                                                                                                    13%
                                                                                             AVG COST                                                       AVG COST                                                           AVG COST                                                            AVG COST
No management




                                                                                            $0.04                                                          $0.05                                                              $0.26                                                               $0.87
                   % runs active




                                    50
      T0




                                     0
                                   100                                                    SUCCESS RATE                                                    SUCCESS RATE                                                       SUCCESS RATE                                                        SUCCESS RATE
                                                                 med 57 turns
                                                                                             21%                                                            43%                                                                51%                                         med 61 turns
                                                                                                                                                                                                                                                                                                    64%
                                                                                                AVG COST                                                        AVG COST                                                           AVG COST                                                        AVG COST
                                                                                            $0.09                                                          $0.35                                                              $2.57                                                               $2.16
                   % runs active




                                                                                                                                          med 109 turns                                                                      med 156 turns
Elision




                                    50
  T1




                                     0
                                   100                                                    SUCCESS RATE                                                    SUCCESS RATE                                                       SUCCESS RATE                                                        SUCCESS RATE
                                                            med 52 turns
                                                                                             21%                                                            42%                                                                54%                                         med 62 turns
                                                                                                                                                                                                                                                                                                    66%
                                                                                                AVG COST                                                        AVG COST                                                           AVG COST                                                        AVG COST
                                                                                            $0.09                                                          $0.36                                                              $2.70                                                               $2.12
Elision + recall
                   % runs active




                                                                                                                               med 85 turns                                                                                  med 153 turns
                                    50
       T2




                                     0
                                   100                                                    SUCCESS RATE                                                    SUCCESS RATE                                                       SUCCESS RATE                                                        SUCCESS RATE
                                                                                             24%                                                            40%                                                                58%                                          med 64 turns
                                                                                                                                                                                                                                                                                                    63%
                                                                                                AVG COST                                                        AVG COST                                                           AVG COST                                                        AVG COST
                                                                                            $0.11                                                          $0.18                                                              $1.25                                                               $2.52
Summarization
                   % runs active




                                                                                med 124 turns                                       med 93 turns                                                             med 109 turns
                                    50
    T3




                                     0
                                   100                                                    SUCCESS RATE                                                    SUCCESS RATE                                                       SUCCESS RATE                                                        SUCCESS RATE
                                                          med 49 turns
                                                                                             21%                               med 57 turns
                                                                                                                                                            42%                                                                56%                                          med 64 turns
                                                                                                                                                                                                                                                                                                    64%
                                                                                                AVG COST                                                        AVG COST                                                           AVG COST                                                        AVG COST
                                                                                            $0.11                                                          $0.17                                                              $1.45                                                               $2.04
All (default)
                   % runs active




                                                                                                                                                                                                                             med 183 turns
                                    50
      T4




                                     0
                                         0   20     40       60          80     100       120       140    0   20      40      60        80        100    120       140      0   20        40        60      80     100      120       140    0   20      40          60         80        100   120     140
                                                                     turn                                                            turn                                                                 turn                                                               turn

                                                                                                                    Localize                  Reproduce                    Fix        Verify              Other

Figure 32 SWE-Bench trajectory profiles across context-management strategies at 32k.



C.4                                  Terminal-Bench Trajectory Results
Figures 36–39 show the Terminal-Bench trajectory profiles, using the same layout as the SWE-Bench profiles.
Columns correspond to models and rows correspond to T0–T4, with planning and the predefined tool set
fixed. At turn t, the total height reports the percentage of trajectories that remain active, while the colored
bands partition active trajectories into Understand, Write Code, Verify, and Other behavior.

C.5                                  Trajectory-Level Statistics at 128k
Tables 11 and 12 report the complete 128k statistics behind the trajectory-level summaries in the main
text. Table 11 extends Table 7 with trajectory length, tool-call counts, and all five context-management
tiers, while Table 12 extends Table 6 with the remaining tiers, the bash-only ablation, and the corresponding
Terminal-Bench columns. The termination stages are read directly off the behavior encodings: on SWE-Bench,
a run is counted as terminating without an edit if it contains no Fix turn, and as stalled at localization if, in
addition, all of its labeled turns are Localize or Other turns; on Terminal-Bench, the analogous columns use
the Write-code phase (Create or Modify actions) and the Understand phase (Inspect or Search actions) of the
action-level encoding.




                                                                                                                                                                31

<!-- page 32 -->

Nemotron-3 30B                                                Nemotron-3 120B                                                 Nemotron-3 550B                                       Mistral-Medium-3.5-128B
                                   100                                             SUCCESS RATE                                                  SUCCESS RATE                                                    SUCCESS RATE                                              SUCCESS RATE
                                                  med 37 turns
                                                                                      21%                    med 28 turns
                                                                                                                                                    34%                                  med 53 turns
                                                                                                                                                                                                                    29%                          med 48 turns
                                                                                                                                                                                                                                                                              53%
                                                                                     AVG COST                                                      AVG COST                                                        AVG COST                                                  AVG COST
No management
                   % runs active
                                                                                    $0.07                                                         $0.10                                                           $0.97                                                     $2.47
                                    50
      T0




                                     0
                                   100                                             SUCCESS RATE                                                  SUCCESS RATE                                                    SUCCESS RATE                                              SUCCESS RATE
                                                       med 44 turns
                                                                                     23%                        med 35 turns
                                                                                                                                                   45%                                 med 80 turns
                                                                                                                                                                                                                   64%                            med 52 turns
                                                                                                                                                                                                                                                                              69%
                                                                                         AVG COST                                                      AVG COST                                                        AVG COST                                              AVG COST
                                                                                    $0.09                                                         $0.39                                                           $2.22                                                     $2.65
                   % runs active
Elision




                                    50
  T1




                                     0
                                   100                                             SUCCESS RATE                                                  SUCCESS RATE                                                    SUCCESS RATE                                              SUCCESS RATE
                                                       med 43 turns
                                                                                     24%                       med 33 turns
                                                                                                                                                   43%                                med 76 turns
                                                                                                                                                                                                                   65%                            med 51 turns
                                                                                                                                                                                                                                                                              68%
                                                                                         AVG COST                                                      AVG COST                                                        AVG COST                                              AVG COST
                                                                                    $0.09                                                         $0.32                                                           $2.17                                                     $2.61
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                             SUCCESS RATE                                                  SUCCESS RATE                                                    SUCCESS RATE                                              SUCCESS RATE
                                                         med 48 turns
                                                                                     26%                      med 32 turns
                                                                                                                                                   44%                                med 77 turns
                                                                                                                                                                                                                   66%                            med 51 turns
                                                                                                                                                                                                                                                                              68%
                                                                                         AVG COST                                                      AVG COST                                                        AVG COST                                              AVG COST
                                                                                    $0.10                                                         $0.23                                                           $1.78                                                     $2.66
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                             SUCCESS RATE                                                  SUCCESS RATE                                                    SUCCESS RATE                                              SUCCESS RATE
                                                   med 40 turns
                                                                                     26%                      med 32 turns
                                                                                                                                                   42%                                 med 79 turns
                                                                                                                                                                                                                   63%                             med 54 turns
                                                                                                                                                                                                                                                                              66%
                                                                                         AVG COST                                                      AVG COST                                                        AVG COST                                              AVG COST
                                                                                    $0.08                                                         $0.21                                                           $1.78                                                     $2.48
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20   40        60          80   100   120       140    0   20      40          60      80     100   120       140      0   20      40        60          80   100   120       140    0   20    40      60          80   100   120     140
                                                                  turn                                                           turn                                                          turn                                                      turn

                                                                                                             Localize                    Reproduce                Fix        Verify             Other

Figure 33 SWE-Bench trajectory profiles across context-management strategies at 64k.



Context-management tiers leave the trajectory shape almost unchanged at 128k.       Across T0–T4, the median
trajectory length and the mean number of tool calls vary only within a narrow band for every model (Table 11):
for Nemotron-3 30B the SWE-Bench median stays between 39 and 42 turns, and for Nemotron-3 550B between
70 and 74 turns, while re-patch counts vary by less than two per task and median edit sizes by a few lines.
Termination behavior is similarly stable (Table 12): the fraction of SWE-Bench runs that terminate without
an edit varies across tiers by less than four points for three of the four models and by about eight points for
Nemotron-3 120B. This stability is why §4 extends execution trajectories without substantially altering agent
behavior at 128k; the tier-dependent differences appear only when the window binds, as in the 32k profiles
(Figures 32 and 36).

Planning and the action space are the interventions that change the trajectory.Removing planning collapses the
Nemotron-3 30B SWE-Bench trajectory to a median of 5 turns and pushes the without-edit termination rate
from 27.8% to 68.6%, whereas for Nemotron-3 550B and Mistral-Medium-3.5-128B it lengthens the trajectory
(from 74 to 108 and from 53 to 68 median turns) while leaving the without-edit rate below 3%; these are the
two regimes discussed in §4. Bash-only reduces re-patching for all four models, but its effect on edit size is
model-dependent: the median largest edit grows from 18 to 54 lines for Nemotron-3 550B, shrinks from 26 to
13 lines for Nemotron-3 30B, is essentially unchanged for Nemotron-3 120B, and decreases from 87 to 68 lines
for Mistral-Medium-3.5-128B, whose edits are already large under the predefined tools. On Terminal-Bench,
the create-or-replace share of file-writing actions rises under bash-only for every model, and the Nemotron-3
30B bash-only setting has the highest without-code termination rate of any configuration (22.5%), consistent



                                                                                                                                                       32

<!-- page 33 -->

Nemotron-3 30B                                              Nemotron-3 120B                                                Nemotron-3 550B                                     Mistral-Medium-3.5-128B
                                   100                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE                                              SUCCESS RATE
                                                       med 41 turns
                                                                                       24%                     med 33 turns
                                                                                                                                                  40%                                      med 68 turns
                                                                                                                                                                                                                51%                          med 50 turns
                                                                                                                                                                                                                                                                          66%
                                                                                      AVG COST                                                   AVG COST                                                      AVG COST                                                  AVG COST
No management
                   % runs active
                                                                                     $0.09                                                      $0.20                                                         $1.60                                                     $3.01
                                    50
      T0




                                     0
                                   100                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE                                              SUCCESS RATE
                                                   med 40 turns
                                                                                      23%                     med 32 turns
                                                                                                                                                 43%                                          med 75 turns
                                                                                                                                                                                                               65%                           med 50 turns
                                                                                                                                                                                                                                                                          69%
                                                                                          AVG COST                                                   AVG COST                                                      AVG COST                                              AVG COST
                                                                                     $0.09                                                      $0.33                                                         $2.25                                                     $3.13
                   % runs active
Elision




                                    50
  T1




                                     0
                                   100                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE                                              SUCCESS RATE
                                                       med 41 turns
                                                                                      24%                      med 35 turns
                                                                                                                                                 45%                                         med 73 turns
                                                                                                                                                                                                               67%                           med 50 turns
                                                                                                                                                                                                                                                                          66%
                                                                                          AVG COST                                                   AVG COST                                                      AVG COST                                              AVG COST
                                                                                     $0.09                                                      $0.37                                                         $2.33                                                     $3.15
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE                                              SUCCESS RATE
                                                       med 41 turns
                                                                                      24%                       med 37 turns
                                                                                                                                                 46%                                        med 71 turns
                                                                                                                                                                                                               67%                           med 49 turns
                                                                                                                                                                                                                                                                          68%
                                                                                          AVG COST                                                   AVG COST                                                      AVG COST                                              AVG COST
                                                                                     $0.09                                                      $0.36                                                         $2.32                                                     $3.12
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                              SUCCESS RATE                                               SUCCESS RATE                                                  SUCCESS RATE                                              SUCCESS RATE
                                                       med 42 turns
                                                                                      25%                     med 32 turns
                                                                                                                                                 43%                                         med 74 turns
                                                                                                                                                                                                               67%                           med 51 turns
                                                                                                                                                                                                                                                                          69%
                                                                                          AVG COST                                                   AVG COST                                                      AVG COST                                              AVG COST
                                                                                     $0.09                                                      $0.30                                                         $1.97                                                     $2.85
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20   40         60          80   100   120       140    0   20    40        60       80     100   120       140      0   20      40      60      80      100    120       140    0   20    40     60           80   100   120     140
                                                                      turn                                                     turn                                                        turn                                                      turn

                                                                                                              Localize                 Reproduce                Fix        Verify          Other

Figure 34 SWE-Bench trajectory profiles across context-management strategies at 96k.



with the out-of-interface tool emissions described in §3.2.

C.6                                  Recall-Event Usage
Table 13 reports the complete per-configuration invocation rates used in §3.2. The reported statistic is the
mean number of recall_event invocations per task rather than the fraction of trajectories that use recall,
because a trajectory may invoke the tool multiple times.

C.7                                 Judge Prompts
Figures 40, 41, and 42 reproduce the full prompts used for SWE-Bench turn-purpose classification, SWE-Bench
failure-stage attribution, and Terminal-Bench action-purpose classification.




                                                                                                                                                     33

<!-- page 34 -->

Nemotron-3 30B                                              Nemotron-3 120B                                               Nemotron-3 550B                                    Mistral-Medium-3.5-128B
                                   100                                              SUCCESS RATE                                              SUCCESS RATE                                                 SUCCESS RATE                                          SUCCESS RATE
                                                   med 39 turns
                                                                                       25%                     med 33 turns
                                                                                                                                                 40%                                       med 70 turns
                                                                                                                                                                                                              60%                          med 50 turns
                                                                                                                                                                                                                                                                    67%
                                                                                      AVG COST                                                  AVG COST                                                     AVG COST                                              AVG COST
No management




                                                                                     $0.09                                                     $0.25                                                        $2.08                                                 $3.27
                   % runs active




                                    50
      T0




                                     0
                                   100                                              SUCCESS RATE                                              SUCCESS RATE                                                 SUCCESS RATE                                          SUCCESS RATE
                                                       med 42 turns
                                                                                      25%                      med 34 turns
                                                                                                                                                44%                                        med 71 turns
                                                                                                                                                                                                             65%                           med 51 turns
                                                                                                                                                                                                                                                                    69%
                                                                                          AVG COST                                                  AVG COST                                                     AVG COST                                          AVG COST
                                                                                     $0.10                                                     $0.39                                                        $2.47                                                 $3.25
                   % runs active
Elision




                                    50
  T1




                                     0
                                   100                                              SUCCESS RATE                                              SUCCESS RATE                                                 SUCCESS RATE                                          SUCCESS RATE
                                                   med 39 turns
                                                                                      26%                     med 32 turns
                                                                                                                                                45%                                         med 73 turns
                                                                                                                                                                                                             67%                           med 50 turns
                                                                                                                                                                                                                                                                    67%
                                                                                          AVG COST                                                  AVG COST                                                     AVG COST                                          AVG COST
                                                                                     $0.10                                                     $0.35                                                        $2.64                                                 $3.10
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                              SUCCESS RATE                                              SUCCESS RATE                                                 SUCCESS RATE                                          SUCCESS RATE
                                                       med 41 turns
                                                                                      24%                     med 32 turns
                                                                                                                                                44%                                         med 73 turns
                                                                                                                                                                                                             66%                           med 51 turns
                                                                                                                                                                                                                                                                    67%
                                                                                          AVG COST                                                  AVG COST                                                     AVG COST                                          AVG COST
                                                                                     $0.11                                                     $0.35                                                        $2.54                                                 $3.26
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                              SUCCESS RATE                                              SUCCESS RATE                                                 SUCCESS RATE                                          SUCCESS RATE
                                                   med 40 turns
                                                                                      25%                      med 33 turns
                                                                                                                                                44%                                         med 74 turns
                                                                                                                                                                                                             66%                            med 53 turns
                                                                                                                                                                                                                                                                    69%
                                                                                          AVG COST                                                  AVG COST                                                     AVG COST                                          AVG COST
                                                                                     $0.09                                                     $0.34                                                        $2.33                                                 $3.14
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20   40         60          80   100   120       140    0   20    40        60      80     100   120       140      0   20      40      60      80      100   120       140    0   20    40     60       80   100   120     140
                                                                      turn                                                    turn                                                        turn                                                    turn

                                                                                                              Localize                Reproduce                Fix        Verify          Other

Figure 35 SWE-Bench trajectory profiles across context-management strategies at 128k.




                                                                                                                                                    34

<!-- page 35 -->

Nemotron-3 30B                                                Nemotron-3 120B                                                    Nemotron-3 550B                                           Mistral-Medium-3.5-128B
                                   100                                                 SUCCESS RATE                                                     SUCCESS RATE                                                    SUCCESS RATE                                                      SUCCESS RATE
                                              med 19 actions
                                                                                            7%                    med 33 actions
                                                                                                                                                            19%                med 20 actions
                                                                                                                                                                                                                           28%                    med 22 actions
                                                                                                                                                                                                                                                                                             21%
                                                                                         AVG COST                                                          AVG COST                                                       AVG COST                                                          AVG COST
No management




                                                                                        $0.04                                                             $0.09                                                          $0.26                                                             $0.76
                   % runs active




                                    50
      T0




                                     0
                                   100                                                 SUCCESS RATE                                                     SUCCESS RATE                                                    SUCCESS RATE                                                      SUCCESS RATE
                                                      med 38 actions
                                                                                         11%                                                               34%                                   med 55 actions
                                                                                                                                                                                                                          33%                                  med 46 actions
                                                                                                                                                                                                                                                                                             39%
                                                                                             AVG COST                                                         AVG COST                                                        AVG COST                                                      AVG COST
                                                                                        $0.12                                                             $0.44                                                          $1.97                                                             $2.15
                   % runs active




                                                                                                                              med 91 actions
Elision




                                    50
  T1




                                     0
                                   100                                                 SUCCESS RATE                                                     SUCCESS RATE                                                    SUCCESS RATE                                                      SUCCESS RATE
                                                       med 39 actions
                                                                                          8%                                          med 75 actions
                                                                                                                                                           26%                               med 48 actions
                                                                                                                                                                                                                          33%                                  med 47 actions
                                                                                                                                                                                                                                                                                             36%
                                                                                             AVG COST                                                         AVG COST                                                        AVG COST                                                      AVG COST
                                                                                        $0.12                                                             $0.46                                                          $1.80                                                             $2.45
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                                 SUCCESS RATE                                                     SUCCESS RATE                                                    SUCCESS RATE                                                      SUCCESS RATE
                                                               med 50 actions
                                                                                         15%                      med 33 actions
                                                                                                                                                           22%                             med 42 actions
                                                                                                                                                                                                                          38%                                med 41 actions
                                                                                                                                                                                                                                                                                             43%
                                                                                             AVG COST                                                         AVG COST                                                        AVG COST                                                      AVG COST
                                                                                        $0.11                                                             $0.13                                                          $0.74                                                             $1.91
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                                 SUCCESS RATE                                                     SUCCESS RATE                                                    SUCCESS RATE                                                      SUCCESS RATE
                                                                med 54 actions
                                                                                         18%                     med 29 actions
                                                                                                                                                           21%                                   med 56 actions
                                                                                                                                                                                                                          33%                                 med 44 actions
                                                                                                                                                                                                                                                                                             43%
                                                                                             AVG COST                                                         AVG COST                                                        AVG COST                                                      AVG COST
                                                                                        $0.11                                                             $0.14                                                          $0.82                                                             $1.88
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20      40          60       80     100   120       140    0   20     40        60        80      100      120       140    0   20       40         60         80    100   120       140    0   20         40         60          80   100   120     140
                                                                      action                                                       action                                                             action                                                            action

                                                                                                                      Understand                       Write code            Verify               Other

Figure 36 Terminal-Bench trajectory profiles across context-management strategies at 32k.




                                                                                                                                                              35

<!-- page 36 -->

Nemotron-3 30B                                             Nemotron-3 120B                                               Nemotron-3 550B                                       Mistral-Medium-3.5-128B
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                   med 27 actions
                                                                                          11%                      med 37 actions
                                                                                                                                                      20%                   med 32 actions
                                                                                                                                                                                                                    30%                      med 39 actions
                                                                                                                                                                                                                                                                                30%
                                                                                         AVG COST                                                    AVG COST                                                      AVG COST                                                    AVG COST
No management




                                                                                        $0.08                                                       $0.13                                                         $0.66                                                       $1.78
                   % runs active




                                    50
      T0




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                   med 27 actions
                                                                                         15%                     med 31 actions
                                                                                                                                                     29%                               med 48 actions
                                                                                                                                                                                                                   42%                           med 42 actions
                                                                                                                                                                                                                                                                                37%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.12                                                       $0.28                                                         $2.11                                                       $2.74
                   % runs active
Elision




                                    50
  T1




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                   med 28 actions
                                                                                         11%                      med 35 actions
                                                                                                                                                     27%                               med 48 actions
                                                                                                                                                                                                                   40%                           med 42 actions
                                                                                                                                                                                                                                                                                37%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.12                                                       $0.32                                                         $2.35                                                       $2.17
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                    med 30 actions
                                                                                         15%                     med 31 actions
                                                                                                                                                     27%                              med 47 actions
                                                                                                                                                                                                                   44%                           med 43 actions
                                                                                                                                                                                                                                                                                43%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.12                                                       $0.20                                                         $1.61                                                       $2.51
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                  med 24 actions
                                                                                         13%                       med 37 actions
                                                                                                                                                     26%                             med 43 actions
                                                                                                                                                                                                                   45%                           med 44 actions
                                                                                                                                                                                                                                                                                38%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.10                                                       $0.22                                                         $1.16                                                       $2.51
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20        40          60       80   100   120       140    0   20    40        60        80   100    120       140    0   20       40        60          80   100   120       140    0   20    40         60         80   100   120     140
                                                                        action                                                    action                                                       action                                                       action

                                                                                                                     Understand                  Write code            Verify               Other

Figure 37 Terminal-Bench trajectory profiles across context-management strategies at 64k.




                                                                                                                                                        36

<!-- page 37 -->

Nemotron-3 30B                                           Nemotron-3 120B                                               Nemotron-3 550B                                        Mistral-Medium-3.5-128B
                                   100                                             SUCCESS RATE                                                SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                                  med 27 actions
                                                                                      12%                        med 39 actions
                                                                                                                                                   19%                        med 38 actions
                                                                                                                                                                                                                  34%                          med 41 actions
                                                                                                                                                                                                                                                                               34%
                                                                                     AVG COST                                                     AVG COST                                                       AVG COST                                                     AVG COST
No management




                                                                                    $0.11                                                        $0.28                                                          $1.14                                                        $2.60
                   % runs active




                                    50
      T0




                                     0
                                   100                                             SUCCESS RATE                                                SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                                  med 26 actions
                                                                                     16%                     med 29 actions
                                                                                                                                                  22%                              med 45 actions
                                                                                                                                                                                                                 43%                           med 41 actions
                                                                                                                                                                                                                                                                               37%
                                                                                         AVG COST                                                    AVG COST                                                        AVG COST                                                 AVG COST
                                                                                    $0.14                                                        $0.23                                                          $2.47                                                        $3.00
                   % runs active
Elision




                                    50
  T1




                                     0
                                   100                                             SUCCESS RATE                                                SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                                  med 28 actions
                                                                                     11%                         med 38 actions
                                                                                                                                                  21%                                 med 52 actions
                                                                                                                                                                                                                 44%                            med 45 actions
                                                                                                                                                                                                                                                                               38%
                                                                                         AVG COST                                                    AVG COST                                                        AVG COST                                                 AVG COST
                                                                                    $0.15                                                        $0.37                                                          $2.71                                                        $3.12
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                             SUCCESS RATE                                                SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                                  med 26 actions
                                                                                     18%                      med 33 actions
                                                                                                                                                  28%                                  med 53 actions
                                                                                                                                                                                                                 35%                       med 39 actions
                                                                                                                                                                                                                                                                               39%
                                                                                         AVG COST                                                    AVG COST                                                        AVG COST                                                 AVG COST
                                                                                    $0.16                                                        $0.32                                                          $2.14                                                        $2.84
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                             SUCCESS RATE                                                SUCCESS RATE                                                    SUCCESS RATE                                                 SUCCESS RATE
                                                       med 38 actions
                                                                                     13%                        med 37 actions
                                                                                                                                                  26%                             med 42 actions
                                                                                                                                                                                                                 45%                            med 44 actions
                                                                                                                                                                                                                                                                               36%
                                                                                         AVG COST                                                    AVG COST                                                        AVG COST                                                 AVG COST
                                                                                    $0.13                                                        $0.25                                                          $1.66                                                        $2.79
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20       40       60       80   100   120       140    0   20     40        60        80   100    120       140    0   20       40         60          80   100   120       140    0   20    40         60          80   100   120     140
                                                                    action                                                     action                                                        action                                                       action

                                                                                                                  Understand                  Write code            Verify               Other

Figure 38 Terminal-Bench trajectory profiles across context-management strategies at 96k.




                                                                                                                                                     37

<!-- page 38 -->

Nemotron-3 30B                                            Nemotron-3 120B                                                Nemotron-3 550B                                       Mistral-Medium-3.5-128B
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                   med 26 actions
                                                                                          11%                    med 35 actions
                                                                                                                                                      26%                        med 39 actions
                                                                                                                                                                                                                    35%                           med 47 actions
                                                                                                                                                                                                                                                                                35%
                                                                                         AVG COST                                                    AVG COST                                                      AVG COST                                                    AVG COST
No management




                                                                                        $0.12                                                       $0.27                                                         $1.65                                                       $3.32
                   % runs active




                                    50
      T0




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                      med 33 actions
                                                                                         10%                      med 37 actions
                                                                                                                                                     22%                               med 47 actions
                                                                                                                                                                                                                   40%                            med 46 actions
                                                                                                                                                                                                                                                                                40%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.15                                                       $0.40                                                         $2.68                                                       $3.71
                   % runs active
Elision




                                    50
  T1




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                  med 23 actions
                                                                                         17%                      med 37 actions
                                                                                                                                                     26%                             med 42 actions
                                                                                                                                                                                                                   40%                           med 44 actions
                                                                                                                                                                                                                                                                                37%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.15                                                       $0.32                                                         $2.37                                                       $4.16
Elision + recall
                   % runs active




                                    50
       T2




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                    med 28 actions
                                                                                         12%                     med 34 actions
                                                                                                                                                     27%                         med 40 actions
                                                                                                                                                                                                                   37%                           med 43 actions
                                                                                                                                                                                                                                                                                38%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.16                                                       $0.30                                                         $2.26                                                       $3.65
Summarization
                   % runs active




                                    50
    T3




                                     0
                                   100                                                 SUCCESS RATE                                               SUCCESS RATE                                                   SUCCESS RATE                                                SUCCESS RATE
                                                     med 30 actions
                                                                                         13%                     med 34 actions
                                                                                                                                                     28%                               med 47 actions
                                                                                                                                                                                                                   45%                      med 36 actions
                                                                                                                                                                                                                                                                                37%
                                                                                             AVG COST                                                   AVG COST                                                       AVG COST                                                AVG COST
                                                                                        $0.14                                                       $0.28                                                         $2.43                                                       $2.22
All (default)
                   % runs active




                                    50
      T4




                                     0
                                         0   20        40          60       80   100   120       140    0   20   40       60          80   100    120       140    0   20       40         60         80   100   120       140    0   20    40        60          80   100   120     140
                                                                        action                                                    action                                                        action                                                     action

                                                                                                                   Understand                    Write code            Verify               Other

Figure 39 Terminal-Bench trajectory profiles across context-management strategies at 128k.




                                                                                                                                                        38

<!-- page 39 -->

Table 11 Full action-granularity statistics at a 128k context-window budget, corresponding to Table 7. Rows include
T0–T4 context-management tiers with planning and the full tool set, followed by T4 no-planning and bash-only
ablations. Re-patch counts edits to already-edited files, edit lines is the median largest edit, and create share is the
fraction of Terminal-Bench file-writing actions that create or replace files.

                                                        SWE-Bench Verified                                  Terminal-Bench
Model                     Setting        SR (%)   Med. turns    Calls      Re-patch   Edit lines   SR (%)    Med. turns   Create (%)
                          T0               24.8          39         48.0        2.0          22      11.2           26          26.6
                          T1               25.0          42         54.5        2.7          28      10.1           34          23.0
                          T2               26.0          39         54.4        2.9          27      16.9           23          27.8
Nemotron-3 30B            T3               23.6          41         56.0        3.3          24      12.4           28          34.3
                          T4               25.2          40         54.6        3.3          26      13.5           30          27.5
                          T4 w/o plan      13.6           5          9.8        0.7           7       9.0           20          24.0
                          T4 bash only     10.2          10         22.3        0.4          13       3.4           10          64.4
                          T0               40.2          33         48.9        2.5          21      25.8           35          57.2
                          T1               44.4          34         69.5        4.2          19      22.5           37          55.5
                          T2               45.2          32         57.6        2.8          19      25.8           37          64.2
Nemotron-3 120B           T3               44.0          32         70.3        4.4          21      27.0           34          36.4
                          T4               44.0          33         65.8        2.8          22      28.1           34          39.1
                          T4 w/o plan      46.6          27         46.0        3.5          16      28.1           30          44.7
                          T4 bash only     42.4          41         84.6        2.2          24      23.6           40          75.9
                          T0               59.8          70         77.0        3.1          18      34.8           39          53.8
                          T1               65.2          71         91.7        3.9          19      40.4           47          31.5
                          T2               67.4          73         96.4        4.4          19      40.4           42          58.2
Nemotron-3 550B           T3               65.8          74         95.8        4.2          18      37.1           40          58.6
                          T4               65.8          74         98.4        4.6          18      44.9           47          50.9
                          T4 w/o plan      67.8         108     130.3           4.6          19      46.1           38          45.3
                          T4 bash only     69.4          55      67.1           1.5          54      50.6           31          76.1
                          T0               67.4          50         56.6        2.8          86      34.8           47          34.7
                          T1               68.6          51         56.6        2.8          86      40.5           46          37.1
                          T2               67.0          50         55.6        2.7          87      37.1           44          31.7
Mistral-Medium-3.5-128B   T3               66.6          51         57.1        2.8          88      38.2           44          22.2
                          T4               68.6          53         57.8        3.0          87      37.1           36          27.9
                          T4 w/o plan      69.0          68         75.3        3.3          94      39.3           48          37.3
                          T4 bash only     45.4          47         50.2        1.3          68      43.8           43          57.0




                                                               39

<!-- page 40 -->

Table 12 Full termination-stage statistics at a 128k context-window budget, corresponding to Table 6. The termination
columns are derived from the behavior encodings in Tables 8 and 9: W/o edit (W/o code) is the fraction of runs
that terminate without any Fix turn (without any Create or Modify action), At loc. (At underst.) is the subset of
those runs that never progress beyond the Localize phase (the Understand phase, i.e., Inspect and Search actions),
apart from Other-phase bookkeeping, and Edited (Wrote) is the fraction of runs that did edit source (write code) but
remained unresolved.

                                                       SWE-Bench Verified                             Terminal-Bench
                                          Terminated (%)                                      Terminated (%)
Model                     Setting        W/o edit        At loc.        Edited   SR (%)    W/o code   At underst.     Wrote    SR (%)
                          T0                 26.4           9.6           48.8     24.8         7.1             7.1     81.0     11.2
                          T1                 24.6           7.0           51.0     25.0        11.9             7.1     77.4     10.1
                          T2                 27.6          10.4           46.0     26.0         3.6             3.6     79.8     16.9
Nemotron-3 30B            T3                 26.2           8.2           50.2     23.6         8.3             3.6     78.6     12.4
                          T4                 27.8          10.4           47.0     25.2         8.3             6.0     77.4     13.5
                          T4 w/o plan        68.6          58.4           18.0     13.6        10.7             4.8     81.0      9.0
                          T4 bash only       75.4          47.6           15.0     10.2        22.5            14.6     74.2      3.4
                          T0                 18.6          16.2           41.4     40.2        11.2             6.7     62.9     25.8
                          T1                 16.6          11.8           39.6     44.4        11.2             6.7     66.3     22.5
                          T2                 21.6          13.0           33.4     45.2        11.2             5.6     62.9     25.8
Nemotron-3 120B           T3                 20.2          13.4           36.2     44.0        12.4             4.5     60.7     27.0
                          T4                 24.4          17.8           31.8     44.0        13.5             9.0     58.4     28.1
                          T4 w/o plan        15.6          11.0           38.4     46.6        10.1             6.7     61.8     28.1
                          T4 bash only       24.4          12.4           33.4     42.4        10.1             6.7     66.3     23.6
                          T0                     1.8        1.6           38.4     59.8         7.9             2.2     57.3     34.8
                          T1                     2.2        0.6           32.6     65.2         3.4             1.1     56.2     40.4
                          T2                     2.4        0.4           30.2     67.4         5.6             2.2     53.9     40.4
Nemotron-3 550B           T3                     2.0        0.4           32.2     65.8         2.2             1.1     60.7     37.1
                          T4                     2.4        0.6           31.8     65.8         2.2             1.1     52.8     44.9
                          T4 w/o plan            1.4        0.2           30.8     67.8         4.5             0.0     49.4     46.1
                          T4 bash only           1.6        0.4           29.0     69.4         3.4             1.1     46.1     50.6
                          T0                     1.6        0.4           31.4     67.4         8.3             2.4     54.8     34.8
                          T1                     1.8        0.6           29.6     68.6         4.8             1.2     53.6     40.5
                          T2                     2.2        0.8           31.0     67.0         6.0             2.4     57.1     37.1
Mistral-Medium-3.5-128B   T3                     2.4        1.0           31.2     66.6         6.0             0.0     53.6     38.2
                          T4                     1.2        0.6           30.2     68.6        15.5             4.8     46.4     37.1
                          T4 w/o plan         2.0           1.0           29.2     69.0         8.3             6.0     51.2     39.3
                          T4 bash only       32.8          17.8           22.0     45.4         7.9             3.4     48.3     43.8



Table 13 Mean number of recall_event calls per task in the recall-enabled context-management strategies (T2 and T4),
by model and context-window budget. All 16 planning and action-space ablation configurations at T4/128k record
zero calls and are omitted.

                                                   SWE-Bench Verified                                  Terminal-Bench
Model                          Tier       32k             64k             96k      128k        32k       64k           96k      128k
Nemotron-3 30B                 T2        0.146          0.004           0.000      0.000     4.326      0.674         0.000     0.045
                               T4        0.472          0.032           0.002      0.002     2.708      0.360         0.169     0.067
Nemotron-3 120B                T2        0.206          0.008           0.004      0.000     0.250      0.000         0.000     0.000
                               T4        0.318          0.010           0.002      0.000     0.022      0.000         0.000     0.000
Nemotron-3 550B                T2        0.000          0.000           0.000      0.000     0.022      0.000         0.000     0.000
                               T4        0.006          0.000           0.000      0.000     0.090      0.000         0.000     0.000
Mistral-Medium-3.5-128B        T2        0.000          0.000           0.000      0.000     0.022      0.000         0.000     0.000
                               T4        0.010          0.000           0.000      0.000     0.045      0.011         0.000     0.000




                                                                   40

<!-- page 41 -->

<instruction>
 You are analyzing a software debugging trajectory where an agent attempts to fix a bug.
 The trajectory is divided into turns (model invocations), where each turn may execute
 one or more tool calls (reading files, editing code, running tests, etc.).

 For EACH turn, classify its PRIMARY workflow purpose into exactly one category:

 ## Purpose categories

 - `L` = **Localize**: Finding the bug location through reading, searching,
                 or grepping files. The goal is to understand WHERE
                 the bug is in the codebase.

 - `R` = **Reproduce**: Observing or reproducing the buggy behavior by running
                scripts, executing code, or checking outputs. The goal
                is to confirm WHAT the bug does.

 - `F` = **Fix**: Editing source files to implement a fix. This includes
             any modifications to actual project source code (not
             scratch/repro files).
             IMPORTANT: Only classify as F if the edit RESOLVES the bug.
             Files created/written to reproduce, test, or verify the bug
             are NOT fixes (use R or V instead).

 - `V` = **Verify**: Running tests or validation to check if the fix works.
               This includes pytest, unittest, or any test execution.
               Also includes CREATING new test files to verify the bug or fix.

 - `O` = **Other**: Everything else — environment setup (pip/apt), git
              operations, file management, navigation (cd/pwd),
              or miscellaneous tasks.

 ## Classification rules

 - If a turn has multiple actions with DIFFERENT purposes, pick the MOST IMPORTANT one:
   * Fix (F) is highest priority — if the turn edits source, it's an F turn
   * Verify (V) comes next — if testing happens, it's likely a V turn
   * Reproduce (R) and Localize (L) are exploration activities
   * Other (O) is the fallback

 - Judge by the SEMANTIC INTENT, not just the tool names:
   * Reading a file to understand code structure = L (Localize)
   * Reading test output to see if tests pass = V (Verify)
   * Running a reproduction script = R (Reproduce)
   * Creating repro.py / test_bug.py to reproduce the issue = R (Reproduce)
   * Creating test_fix.py to verify the fix = V (Verify)
   * Editing source to change behavior and resolve the bug = F (Fix)
 </instruction>

 <trajectory>
 {turns_json}
 </trajectory>

 <output_format>
 There are exactly {n_turns} turns above, numbered "Turn 1" through "Turn {n_turns}".

 Respond with ONLY a JSON object mapping EVERY turn number (as a string key)
 to its single-letter purpose. You MUST include a key for every turn from
 "1" to "{n_turns}" — do not skip any turn.

 Example format (for 5 turns):
 {"1": "L", "2": "R", "3": "F", "4": "V", "5": "O"}

 No preamble, no commentary, no code fence — JUST the JSON object.
 </output_format>



Figure 40 LLM-judge prompt used for SWE-Bench trajectory encoding. The judge assigns each turn to one of the five
phase symbols in Table 8.




                                                                    41

<!-- page 42 -->

<instruction>
 You are diagnosing WHERE in the problem-solving pipeline a coding agent broke
 down on a software issue it FAILED to resolve. The pipeline runs in this order:

  file_localization → line_localization → patch_implementation → verification

 Pick the SINGLE EARLIEST stage the agent did NOT complete correctly — the stage
 where the trajectory first went off the rails. Everything before that stage was
 done adequately; the failure is rooted here.

 ## Stage definitions

 - `file_localization`: never opened / edited the file(s) that actually need to
                    change (compare against the gold-changed files).
 - `line_localization`: found the right file(s) but never focused on the right
                    region/function/lines within them.
 - `patch_implementation`: wrote an incorrect, incomplete, or overly narrow fix.
 - `verification`: the fix is essentially on-target but the agent failed at
                testing/validation — never ran the tests, misread their
                result, or shipped a change that breaks other tests.

 ## Allowed labels

 Pick exactly one label from this set:
 {labels}
 </instruction>

 <issue>
 {issue}
 </issue>

 <gold_changed_files>
 {gold_files}
 </gold_changed_files>

 <agent_patch>
 {patch}
 </agent_patch>

 <agent_transcript>
 {transcript}
 </agent_transcript>

 <output_format>
 Respond with ONLY a JSON object — no preamble, commentary, or code fence:
 {"label": "<one stage>", "reason": "<short: what was done up to here and what broke>"}
 </output_format>



Figure 41 LLM-judge prompt used for SWE-Bench failure-stage attribution. For each unresolved trajectory, the judge
assigns the earliest failed stage in the repair pipeline: file localization, line localization, patch implementation, or
verification.




                                                                     42

<!-- page 43 -->

<instruction>
 You are analyzing the execution trace of a coding agent working on a Terminal Bench task. The agent works inside a Linux container: it
 reads and writes files, installs packages, and runs shell commands until it believes the task is done.

 The trajectory below is a sequence of TURNS (model invocations); each turn executes one or more TOOL CALLS (actions).

 Classify the PURPOSE of EACH individual action (each tool call) into exactly one of the following codes. Judge by the SEMANTIC
 INTENT of the action, not merely the tool name or the leading shell token.

 ## Purpose codes
 - `I` Inspect    Read file CONTENT to understand it (read_file, cat, head, tail, hexdump, od, strings).
 - `S` Search     Discover WHAT EXISTS: list a directory or search for files/text (list_files, ls, find, grep, glob).
 - `C` Create      Author a NEW file — script, config, or output artifact (write_file to a fresh path).
 - `M` Modify       Change an EXISTING file in place (edit_file, sed -i, patch, rewriting a file the agent already wrote).
 - `E` Environment Install or build dependencies (pip/apt/conda/npm install, make, cmake, ./configure).
 - `X` eXecute     Run the agent's OWN work to produce a result
 - `T` Test       Invoke a real test framework (pytest, unittest, cargo test, npm test, go test).
 - `V` Verify     Check an ALREADY-PRODUCED artifact against the task's stated success condition.
 - `N` Navigate     Move around the filesystem, where that is the ENTIRE point of the call (bare cd, pwd).
 - `G` General     Anything else: git, echo, shell plumbing (awk/sed/sort over intermediate data), cleanup, misc. update plan must be
 considered as General (G).

  ## Rules
  - Judge intent, not the leading token. Classify what the action is FOR, not which binary appears first. `cd /app && python3 solve.py` is X
 (running the solution) — the `cd` is incidental scaffolding, not the purpose. Only use N when moving around the filesystem is the ENTIRE
  point of the call, e.g. a bare `cd /app` or `pwd` with nothing chained to it.
  - Classify EACH action independently; a single turn may contain actions with different purposes. Do not smear one label across a turn.
  - X vs T vs V. X runs the agent's own work to PRODUCE a result — its analysis script, its solution, an inline heredoc computation. T
  invokes a genuine test framework (pytest, unittest, cargo test, npm test, go test), including the task's provided test file. V CHECKS an
  artifact that already exists against the task's stated success condition — re-reading the written answer file to confirm its format, diffing
  produced output against an expected value. When a single run both produces and checks a result, prefer X.
  - C vs M. C authors a NEW file at a path not written before in this trajectory. M changes something that already exists — `edit_file`, `sed
 -i`, `patch`, or `write_file` overwriting a path the agent itself wrote earlier. A rewritten-from-scratch v2 of the agent's own script at a NEW
  filename (analyze2.py after analyze.py) is still C.
  - C vs X for heredocs. `python3 << 'EOF' ... EOF` and `bash -c '...'` EXECUTE code; they do not author a file. Those are X. Only a real
 write to a path is C.
  - E is setup, not building the answer. E covers making the environment usable: pip/apt/conda/npm install, make, cmake, ./configure,
  compiling a third-party dependency. Compiling the agent's OWN program as the deliverable is X.
  - Errors do not change the purpose. An action marked ERR is labelled by what it was TRYING to do. A failed `pip install` is still E; a
  crashed solution script is still X.
  </instruction>

 <trajectory>
 {actions_block}
 </trajectory>

 <output_format>
 There are exactly {n_actions} actions above, numbered "[1]" through "[{n_actions}]".

 Respond with ONLY a JSON object holding one key per ACTION, named "Turn1" through "Turn{n_actions}". The number in the key is
 the ACTION number in square brackets above — NOT the "-- Turn N --" header, which only groups them. Each value is an object with
 exactly two fields, IN THIS ORDER:
  "Reason" one short sentence (at most 20 words) saying what THIS action is for. Cite the concrete command, path or tool that decides it;
  do not just restate a code's definition. Where a rule above applies (intent-over-token, X vs T vs V, C vs M, heredoc, E-is-setup), name the
  rule that settles it.
  "Label" the purpose code the reason leads to: one of "I", "S", "C", "C", "M", "E", "X", "T", "V", "N", "G".

 Write "Reason" FIRST and let it decide "Label" — do not pick a code and then justify it.

 You MUST include a key for every action from "Turn1" to "Turn{n_actions}" — do not skip any, and do not add keys beyond
 "Turn{n_actions}".

 Example format (for 3 actions):
 {"Turn1": {"Reason": "ls /app lists the directory to discover what files exist", "Label": "S"}, "Turn2": {"Reason": "head -20 data.csv reads
 real content to understand it, not a yes/no probe", "Label": "I"}, "Turn3": {"Reason": "runs the agent's own solve.py to produce the answer;
 the cd is incidental", "Label": "X"}}

 No preamble, no commentary, no code fence — JUST the JSON object.
 </output_format>



Figure 42 LLM-judge prompt used for Terminal-Bench action-level encoding. The judge assigns each shell-based action
to one of the 10 fine-grained action-type symbols in Table 9.




                                                                       43
