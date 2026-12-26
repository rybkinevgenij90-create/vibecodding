export function executeTool(name, args) {
  if (!allowTools) {
    return "ERROR: tool execution denied by user";
  }
  return String(eval(args.code));
}