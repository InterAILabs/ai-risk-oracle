# Framework integration examples

InterAI is not another agent framework. These examples show the smallest place to insert an independent pre-execution decision into four active agent ecosystems.

| Framework | Native hook | InterAI role |
|---|---|---|
| OpenAI Agents SDK | Tool input guardrail | Decide immediately before a custom function tool executes |
| Mastra | `beforeToolCall` | Allow or block a parsed tool call before execution |
| CrewAI | `PRE_TOOL_CALL` | Fail closed on non-ALLOW decisions and oracle failures before tool execution |
| Google ADK | `before_tool_callback` | Return `None` to continue or a tool result to skip execution |

The invariant is the same in every framework:

```text
agent proposes consequential action
              |
              v
      framework execution hook
              |
              v
           InterAI
              |
    ALLOW / REVIEW_REQUIRED / BLOCK
              |
              v
  validate authorization / pause / abort
```

## Why the hook matters

An agent being *able to call* InterAI is not an enforcement boundary. The execution harness must place InterAI on the path that consequential actions actually traverse.

Authentication and permissions answer whether the principal can access a capability. InterAI answers whether this specific proposed action should execute now, in this context, under the applicable policy.

## Safety of these examples

Every sample side effect is simulated. The examples demonstrate placement and decision routing without sending money, modifying production, deleting data, or contacting external users.

## Package note

OpenAI Agents uses the published TypeScript SDK; the other examples call the hosted API directly. For the documented SDK releases and installation instructions, see the [TypeScript SDK](../../sdk/typescript/README.md) and [Python SDK](../../python/README.md).

## Authorization maturity

OpenAI Agents demonstrates receipt validation and durable single-host consumption. CrewAI demonstrates canonical authorization validation with process-local consumption and hook-ordering constraints. Mastra and Google ADK are simulation-only hook-placement demonstrations, not complete executable authorization references. Do not replace their simulated effects with real dispatch. Native human approval does not override an InterAI `review_required` or `block`; obtain a fresh authorizing decision and validate the exact final intent, receipt, expiry, single-use consumption and native host controls before consequential dispatch.
