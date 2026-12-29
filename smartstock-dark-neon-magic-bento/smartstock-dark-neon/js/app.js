/* SmartStock — shared frontend behaviour */

function toggleSidebar(){
  const sidebar = document.querySelector('.sidebar');
  if (sidebar) sidebar.classList.toggle('open');
}

function showToast(message){
  let toast = document.querySelector('.toast');
  if (!toast){
    toast = document.createElement('div');
    toast.className = 'toast';
    document.body.appendChild(toast);
  }
  toast.textContent = message;
  toast.classList.add('show');
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => toast.classList.remove('show'), 2600);
}

function showPasswordHover(inputId){
  const input = document.getElementById(inputId);
  if (input) input.type = 'text';
}

function hidePasswordHover(inputId){
  const input = document.getElementById(inputId);
  if (input) input.type = 'password';
}

function fakeLogin(event){
  event.preventDefault();
  showToast('Login successful — redirecting…');
  setTimeout(() => { window.location.href = 'dashboard.html'; }, 900);
}

function fakeSignup(event){
  event.preventDefault();
  showToast('Account created — please log in');
  setTimeout(() => { window.location.href = 'login.html'; }, 900);
}

function resetPassword(event){
  event.preventDefault();
  showToast('Password reset successfully');
  setTimeout(() => { window.location.href = 'login.html'; }, 900);
}

function filterTable(){
  const input = document.getElementById('inventorySearch');
  const table = document.getElementById('inventoryTable');
  if (!input || !table) return;
  const query = input.value.trim().toLowerCase();
  table.querySelectorAll('tbody tr').forEach(row => {
    row.style.display = row.textContent.toLowerCase().includes(query) ? '' : 'none';
  });
}

/* ---- scroll reveal: fades/animates cards, panels, table rows, filters etc.
   into view as the user scrolls, on every page that uses these shared classes ---- */
function initScrollReveal(){
  const targets = document.querySelectorAll(
    '.feature, .stat-card, .panel, .alert-banner, .filter, .profile-card, .forecast-hero'
  );
  if (!targets.length) return;

  if (!('IntersectionObserver' in window)){
    targets.forEach(el => el.classList.add('in-view'));
    return;
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting){
        entry.target.classList.add('in-view');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

  targets.forEach(el => observer.observe(el));
}

document.addEventListener('DOMContentLoaded', initScrollReveal);

/* click outside mobile sidebar to close it */
document.addEventListener('click', (e) => {
  const sidebar = document.querySelector('.sidebar');
  const menuBtn = document.querySelector('.menu-btn');
  if (!sidebar || !sidebar.classList.contains('open')) return;
  if (sidebar.contains(e.target) || (menuBtn && menuBtn.contains(e.target))) return;
  sidebar.classList.remove('open');
});
