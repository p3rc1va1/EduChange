/** 1172 -> "19 min", 185 -> "3 min" (rounded, at least 1). */
export function formatDuration(seconds: number): string {
  return `${Math.max(1, Math.round(seconds / 60))} min`;
}
