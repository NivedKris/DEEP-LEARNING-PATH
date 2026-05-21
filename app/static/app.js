document.addEventListener('DOMContentLoaded', () => {
  const completeBtn = document.getElementById('complete-btn');
  const undoBtn     = document.getElementById('undo-btn');
  const statusBadge = document.getElementById('status-badge');

  // ── Toast ──────────────────────────────────────────────────────────────────
  function showToast(msg) {
    const existing = document.querySelector('.dl-toast');
    if (existing) existing.remove();

    const toast = document.createElement('div');
    toast.className = 'dl-toast';
    toast.textContent = msg;

    Object.assign(toast.style, {
      position: 'fixed',
      bottom: '2rem',
      left: '50%',
      transform: 'translateX(-50%) translateY(8px)',
      background: 'rgba(18,18,18,0.95)',
      border: '1px solid rgba(255,255,255,0.08)',
      backdropFilter: 'blur(20px)',
      color: 'rgba(255,255,255,0.7)',
      fontSize: '0.72rem',
      fontFamily: 'inherit',
      fontWeight: '300',
      letterSpacing: '0.06em',
      textTransform: 'uppercase',
      padding: '0.55rem 1.25rem',
      borderRadius: '100px',
      zIndex: '9999',
      opacity: '0',
      transition: 'opacity 0.25s ease, transform 0.25s ease',
      pointerEvents: 'none',
    });

    document.body.appendChild(toast);
    requestAnimationFrame(() => {
      toast.style.opacity = '1';
      toast.style.transform = 'translateX(-50%) translateY(0)';
    });

    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(-50%) translateY(8px)';
      setTimeout(() => toast.remove(), 300);
    }, 2200);
  }

  // ── Complete ───────────────────────────────────────────────────────────────
  if (completeBtn) {
    completeBtn.addEventListener('click', async () => {
      const id = completeBtn.dataset.topicId;
      try {
        const res = await fetch(`/topic/${id}/complete`, { method: 'POST' });
        if (res.ok) {
          completeBtn.classList.add('hidden');
          undoBtn.classList.remove('hidden');
          statusBadge.classList.remove('hidden');
          showToast('Marked complete');
        }
      } catch (e) {
        showToast('Something went wrong');
      }
    });
  }

  // ── Undo ───────────────────────────────────────────────────────────────────
  if (undoBtn) {
    undoBtn.addEventListener('click', async () => {
      const id = undoBtn.dataset.topicId;
      try {
        const res = await fetch(`/topic/${id}/uncomplete`, { method: 'POST' });
        if (res.ok) {
          undoBtn.classList.add('hidden');
          completeBtn.classList.remove('hidden');
          statusBadge.classList.add('hidden');
          showToast('Unmarked');
        }
      } catch (e) {
        showToast('Something went wrong');
      }
    });
  }
});
