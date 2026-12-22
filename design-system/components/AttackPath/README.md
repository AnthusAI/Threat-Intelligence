# AttackPath
How an attacker's input travels to an action, and where the control belongs.

**Provide:** the untrusted input, the trusted input it rides alongside (if any), the model or agent, the actions it can take, and the one the attack reaches.

- Run top to bottom. Inputs on top, the model in the middle, actions at the bottom.
- The untrusted input is an `{alert-fill}` tile with the `#file` glyph in `{alert-mark}`; the user's request is a `{human-fill}` tile with `#person`.
- The model is a `{model-fill}` tile with `#machine` in `{model-mark}` and a short second line that says what it does wrong ("reads both as one request").
- The action the attack reaches is the focal tile; the path from the untrusted input to it is `{focal-mark}` at the connector weight. Other paths are `{structure}`.
- A control that is missing, or that has to be added, is a dashed bar across every path, labelled in `{ink-muted}` above it. A control that exists is a solid wall with its gap.
