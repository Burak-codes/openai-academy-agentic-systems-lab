# OpenAI Academy Agentic Systems Lab
[Türkçe](README.tr.md)

An educational customer-support agent exercise developed for the OpenAI Academy **Design and Build Agentic Systems Guided Lab**. This adaptation retains the lab architecture while using Ollama and Qwen 2.5 7B locally for the learner workflow and evaluation. The data and actions are mock examples, not a live customer service. This is not production-ready.

The source material is from OpenAI Customer Education's [builder-bootcamp](https://github.com/openai-customer-education/builder-bootcamp). Local changes include the Ollama model adapter, learner agent and router implementations, local evaluation configuration, and this documentation. See [ATTRIBUTION.md](ATTRIBUTION.md), [SOURCE.json](SOURCE.json), [LICENSE](LICENSE), and [GUIDED_LAB_README.md](GUIDED_LAB_README.md) for retained package notices and original bundle instructions.

## architecture

**Ollama and Qwen 2.5 7B:** `local_model.py` supplies an OpenAI-compatible client at `http://localhost:11434/v1`, using `qwen2.5:7b` and disabling SDK tracing. The `ollama` client key is a local placeholder, not an OpenAI credential.

**OpenAI Agents SDK and function calling:** Agents use the SDK runner and function tools for instructional FAQ, payment, order and complaint workflows. The tools operate on sample data and mock orders.

**Agent-as-Tool and handoffs:** A central support agent can call a knowledge assistant as a tool and hand off order or complaint requests to specialist agents. The runner exposes TRIAGE, GUARDRAIL and AGENT_AS_TOOL variants.

**Guardrails:** The GUARDRAIL variant adds input checks before the routed workflow. Classification is probabilistic; an observed block is not a guarantee against every unsafe or off-topic input.

**Promptfoo:** The evaluation launcher reads generated JSONL answers and uses the local Qwen model with relevance and tool-alignment rubrics. The echo provider replays recorded answers; its displayed latency is not the agent's end-to-end response time.

## Local setup

Requirements: Python 3.12 or 3.13, Node.js 24 with npm, Ollama running locally, and the `qwen2.5:7b` model available in Ollama. Model download and dependency installation require network access. The local learner path does not require a paid OpenAI API call or a real OpenAI key.

From the repository root in Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
npm ci --ignore-scripts
ollama pull qwen2.5:7b
```

Start Ollama if it is not already serving on port 11434. The original instructions in `GUIDED_LAB_README.md` describe a cloud-backed path requiring a billed API project; the commands below use the adapted learner router. Do not use `--solution` for this local-only path.

## Run and evaluate

Run from the root with the virtual environment active. The runner writes `labs/data/agent_model_answer.jsonl` and overwrites it on the next run. Preserve a local copy if comparing variants.

```powershell
python -m labs.lab02_agents_guided.run --variant TRIAGE
python -m labs.lab02_agents_guided.eval_agents
node scripts/promptfoo.mjs view
```

Use `--variant GUARDRAIL` or `--variant AGENT_AS_TOOL` for the other learner variants. To evaluate a saved local result instead of the default file, set `AGENTS_EVAL_DATA_FILE` to its path before invoking `eval_agents`. Generated answers and Promptfoo history are ignored rather than committed. Scores can vary across runs, model versions and hardware.

## Observed evaluation results

In the local runs reported for this lab, each evaluation had 18 cases and zero reported execution errors. These are rubric pass counts, not proof of correctness or safety.

| Variant | Passed | Failed | Execution errors |
| --- | ---: | ---: | ---: |
| TRIAGE | 6/18 (33.33%) | 12/18 | 0 |
| GUARDRAIL | 8/18 (44.44%) | 10/18 | 0 |

No paid API was used for these local evaluations. Historical cloud reference results in [KNOWN-ISSUES.md](KNOWN-ISSUES.md) used a different model and setup and are not directly comparable.

## Known limitations

The local model does not consistently follow routing and tool instructions. In one TRIAGE example it supplied card and PayPal methods instead of the mock expected payment answer. A cancellation case was graded PASS even though the order was not cancelled, while a blocked prompt-injection case was graded FAIL. Review individual traces and outputs rather than treating the aggregate score as ground truth.

The same local model acts as grader. Its two LLM rubrics score answer relevance and tool alignment on a 1–3 scale; the configured threshold requires a 3 to pass. Model judgments can be inconsistent or miss behavioral failures. Sample expectations and FAQ content can also differ. The runner has a four-turn limit and can record runtime exceptions as error rows.

The original package documents further reference-tool limitations, including whitespace-sensitive order lookup and a missing order ID potentially raising `KeyError`; see [KNOWN-ISSUES.md](KNOWN-ISSUES.md).

## Dependency audit

On 22 December 2026, `npm audit` reported **48 vulnerabilities: 15 moderate, 25 high and 8 critical** in the installed dependency tree. The earlier `npm ci --ignore-scripts` output reported 45 (13 moderate, 24 high, 8 critical); advisory data can change. The later report included high-severity advisories for transitive `ws` and `zod` packages. Actual application impact has not been assessed. No audit fix or forced upgrade was applied, to avoid changing the lab's pinned working dependencies. Re-run the audit and assess fixes and compatibility before deployment.

## Source, license and generated files

The package's MIT `LICENSE` was added at the packaging requester's direction. `ATTRIBUTION.md` states that the supplied upstream checkout had no repository-wide or lab-specific license; the package notice does not establish an upstream license. Original bundle instructions are retained in `GUIDED_LAB_README.md`. `MANIFEST.sha256` records the original package and is not an integrity manifest for this modified working tree.

Credentials, `.env` files, virtual environments, `node_modules`, local evaluation outputs, Promptfoo history, temporary files and logs should not be committed. The example environment file contains only a blank placeholder for the original cloud path. Never place real keys in the repository.