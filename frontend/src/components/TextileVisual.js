export function TextileVisual({ visualKey = "tote", label, testId }) {
  return (
    <div
      className={`textile-visual textile-visual--${visualKey}`}
      role="img"
      aria-label={label}
      data-testid={testId}
    >
      <span className="textile-visual__loom" />
      <span className="textile-visual__thread textile-visual__thread--one" />
      <span className="textile-visual__thread textile-visual__thread--two" />
      <span className="textile-visual__motif textile-visual__motif--one" />
      <span className="textile-visual__motif textile-visual__motif--two" />
      <span className="textile-visual__shape" />
    </div>
  );
}