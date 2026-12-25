let timer;

/** Status toast global untuk umpan balik aksi (salin, bagikan, dll.). */
export const toast = $state({
  message: '',
  visible: false,
  tone: 'success',
});

export function showToast(message, tone = 'success') {
  toast.message = message;
  toast.tone = tone;
  toast.visible = true;
  clearTimeout(timer);
  timer = setTimeout(() => {
    toast.visible = false;
  }, 2800);
}
