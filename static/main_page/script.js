const btn = document.getElementById('settingsBtn');
const panel = document.getElementById('panelSettings');
let hideTimeout;

btn.addEventListener('click', () => {
    panel.style.display = 'block';
});

panel.addEventListener('mouseenter', () => {
    clearTimeout(hideTimeout);
});
panel.addEventListener('mouseleave', () => {
    hideTimeout = setTimeout(() => {
        panel.style.display = 'none';
    }, 500);
});
btn.addEventListener('mouseleave', () => {
    hideTimeout = setTimeout(() => {
        panel.style.display = 'none';
    }, 500);
});
btn.addEventListener('mouseenter', () => {
    clearTimeout(hideTimeout);
});