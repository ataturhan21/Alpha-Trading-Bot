Fixes #<n>

<!-- Use Refs instead of Fixes for partial delivery. Delete unused sections and instructions. -->

## What changes for the user

<1–2 plain sentences: what someone sees or can do now that they could not before>

<!-- For bug fixes and bug reports only. Keep this table under What changes for the user. -->

| Question | Answer |
|---|---|
| What | <what broke> |
| How | <how it happened> |
| Why | <root cause> |
| Where | <affected feature or location> |
| When | <first seen and change that introduced it> |
| Who | <responsible process or system> |

## See it

| Before | After |
|---|---|
| <screenshot or output> | <screenshot or output> |

<For changes without a screen, replace the table with 1 line saying why nothing visible changes>

## Risk

**<low | medium | high>**: <1 reason> · Size: +<n> −<n> lines in <n> files

| If it breaks you will see | Undo |
|---|---|
| <the symptom to watch for> | <revert this PR, or the exact step> |

## Proof

| Check | Result |
|---|---|
| <smallest test that covers the change> | ✅ <count> passed |
| <test that failed before and passes now> | ✅ |
| Live check after deploy | ⏳ <what will be checked, then post the result in a comment> |

## Also in this PR

- <each bundled small fix, 1 line; delete this part if none>

## Not in this PR

- <what was left out on purpose and where it is tracked; delete this part if none>
