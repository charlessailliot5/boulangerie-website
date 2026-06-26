// ===== Données produits =====
const products = [
  { icon: '🥖', name: 'Baguette Tradition', desc: 'Croûte croustillante, mie alvéolée. Notre classique au levain.', price: '1,20 €' },
  { icon: '🥐', name: 'Croissant pur beurre', desc: 'Feuilletage doré, fondant à cœur. Beurre AOP de Charentes.', price: '1,30 €' },
  { icon: '🍞', name: 'Pain de campagne', desc: 'Farine de seigle et froment, longue fermentation.', price: '3,50 €' },
  { icon: '🥨', name: 'Pain au chocolat', desc: 'Deux barres de chocolat noir dans un feuilletage généreux.', price: '1,40 €' },
  { icon: '🧁', name: 'Madeleine maison', desc: 'Moelleuse, parfumée à la fleur d\'oranger.', price: '0,90 €' },
  { icon: '🥧', name: 'Tarte aux pommes', desc: 'Pâte sablée, pommes fondantes et caramel maison.', price: '3,80 €' },
  { icon: '🍰', name: 'Éclair au café', desc: 'Pâte à choux garnie de crème pâtissière au café.', price: '2,90 €' },
  { icon: '🥯', name: 'Brioche tressée', desc: 'Mie filante, dorée à l\'œuf. Idéale pour le petit-déjeuner.', price: '4,20 €' },
  { icon: '🫓', name: 'Fougasse aux olives', desc: 'Pain plat parfumé à l\'huile d\'olive et aux herbes.', price: '3,20 €' },
];

// Injection des produits
const grid = document.getElementById('products-grid');
if (grid) {
  grid.innerHTML = products.map(p => `
    <article class="product-card reveal">
      <div class="product-card__img">${p.icon}</div>
      <div class="product-card__body">
        <h3 class="product-card__title">${p.name}</h3>
        <p class="product-card__desc">${p.desc}</p>
        <span class="product-card__price">${p.price}</span>
      </div>
    </article>
  `).join('');
}

// ===== Header au scroll =====
const header = document.getElementById('header');
window.addEventListener('scroll', () => {
  header.classList.toggle('scrolled', window.scrollY > 50);
});

// ===== Menu mobile =====
const navToggle = document.getElementById('nav-toggle');
const navMenu = document.getElementById('nav-menu');
navToggle?.addEventListener('click', () => navMenu.classList.toggle('active'));
document.querySelectorAll('.nav__link').forEach(link =>
  link.addEventListener('click', () => navMenu.classList.remove('active'))
);

// ===== Animation au scroll (reveal) =====
// On active le mode reveal uniquement si IntersectionObserver est supporté
if ('IntersectionObserver' in window) {
  document.documentElement.classList.add('js-reveal');
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });

  document.querySelectorAll('.value, .product-card, .about__content, .about__image, .hours__card, .section__title, .section__subtitle')
    .forEach(el => { el.classList.add('reveal'); observer.observe(el); });
}

// ===== Formulaire de contact (simulation) =====
const form = document.getElementById('contact-form');
const feedback = document.getElementById('form-feedback');
form?.addEventListener('submit', (e) => {
  e.preventDefault();
  const name = document.getElementById('name').value.trim();
  feedback.textContent = `Merci ${name} ! Votre message a bien été envoyé. 🥖`;
  form.reset();
  setTimeout(() => { feedback.textContent = ''; }, 6000);
});

// ===== Année dynamique dans le footer =====
const year = new Date().getFullYear();
document.querySelectorAll('.footer p').forEach(p => {
  p.innerHTML = p.innerHTML.replace('2026', year);
});
