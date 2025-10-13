// Navegación simple de slides
const slides = Array.from(document.querySelectorAll('.slide'));
let idx = 0;
const counter = document.getElementById('counter');
const progressIndicator = document.getElementById('progress-indicator');

function show(i){
  slides.forEach(s => s.classList.remove('active'));
  slides[i].classList.add('active');
  counter.textContent = (i+1) + ' / ' + slides.length;
  document.title = slides[i].dataset.title + ' — Pipelines';
  
  // Update progress bar
  const progress = ((i + 1) / slides.length) * 100;
  progressIndicator.style.width = progress + '%';
  
  // Animate elements in
  const animateElements = slides[i].querySelectorAll('.slide-header, .card, .pipeline-type, .stage, .recommendation, .tool-card');
  animateElements.forEach((element, index) => {
    element.style.animationDelay = (index * 0.1) + 's';
    element.classList.add('animate-in');
  });
}

document.getElementById('next').addEventListener('click', () => { 
  idx = Math.min(idx+1, slides.length-1); 
  show(idx); 
});

document.getElementById('prev').addEventListener('click', () => { 
  idx = Math.max(idx-1, 0); 
  show(idx); 
});

document.addEventListener('keydown', (e) => {
  if(e.key === 'ArrowRight') { 
    idx = Math.min(idx+1, slides.length-1); 
    show(idx); 
  }
  if(e.key === 'ArrowLeft') { 
    idx = Math.max(idx-1, 0); 
    show(idx); 
  }
});

// Botón de inicio en la portada
document.getElementById('start-presentation').addEventListener('click', () => {
  idx = 1; // Ir a la primera diapositiva después de la portada
  show(idx);
});

// Inicializar
show(0);

// Inicializar highlight.js para resaltado de código
document.addEventListener('DOMContentLoaded', function() {
  if (typeof hljs !== 'undefined') {
    hljs.highlightAll();
  }
});


