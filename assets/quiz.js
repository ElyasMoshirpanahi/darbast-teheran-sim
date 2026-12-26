// <div class="quiz"> with <fieldset data-answer="1" data-why="..."><legend/><button/>...; data-answer counts from 0
document.querySelectorAll('.quiz fieldset').forEach(f => {
  const out = document.createElement('output'); f.append(out);
  const buttons = [...f.querySelectorAll('button')];
  buttons.forEach((b, i) => { b.type = 'button'; b.onclick = () => {
    const right = i === Number(f.dataset.answer);
    b.classList.add(right ? 'ok' : 'no');
    out.textContent = right ? 'Correct. ' + f.dataset.why : 'Not that one. Try again.';
    if (right) buttons.forEach(x => { x.disabled = true; });
  }; });
});
