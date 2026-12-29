/* ==========================================================
   MAGIC BENTO — auto-enhances SmartStock's cards with:
     - a cursor-tracking border glow
     - drifting particles on hover
     - a click ripple
     - a global spotlight that follows the cursor page-wide

   Applies automatically to: .panel, .stat-card, .auth-card,
   .profile-card, .forecast-hero, .alert-banner

   Requires GSAP (loaded via CDN in each page, before this file).
   ========================================================== */
(() => {
  const CONFIG = {
    particleCount: 12,
    glowColor: '139, 92, 246', // violet, matches --amber in style.css
    spotlightRadius: 400,
    clickEffect: true,
    enableStars: true,
    enableSpotlight: true,
    enableBorderGlow: true,
    enableTilt: false,
    enableMagnetism: false,
    disableAnimations: false
  };

  const CARD_SELECTOR = '.panel, .stat-card, .auth-card, .profile-card, .forecast-hero, .alert-banner';
  const MOBILE_BREAKPOINT = 768;

  const isMobile = () => window.innerWidth <= MOBILE_BREAKPOINT;

  const createParticle = (x, y) => {
    const el = document.createElement('div');
    el.className = 'magic-bento-particle';
    el.style.left = `${x}px`;
    el.style.top = `${y}px`;
    return el;
  };

  const calculateSpotlightValues = radius => ({
    proximity: radius * 0.5,
    fadeDistance: radius * 0.75
  });

  const updateCardGlow = (card, mouseX, mouseY, glow, radius) => {
    const rect = card.getBoundingClientRect();
    const relativeX = ((mouseX - rect.left) / rect.width) * 100;
    const relativeY = ((mouseY - rect.top) / rect.height) * 100;

    card.style.setProperty('--glow-x', `${relativeX}%`);
    card.style.setProperty('--glow-y', `${relativeY}%`);
    card.style.setProperty('--glow-intensity', glow.toString());
    card.style.setProperty('--glow-radius', `${radius}px`);
  };

  const hasGsap = typeof window.gsap !== 'undefined';

  // -------------------------------------------------------
  // Border glow overlay (inserted as a child, not a pseudo
  // element, since some cards already use ::before/::after)
  // -------------------------------------------------------
  function attachBorderGlow(card) {
    const glow = document.createElement('div');
    glow.className = 'magic-bento-glow';
    card.appendChild(glow);
  }

  // -------------------------------------------------------
  // Particle + tilt + magnetism + click ripple behavior
  // -------------------------------------------------------
  function attachCardInteractions(card, opts) {
    const { particleCount, glowColor, enableTilt, enableMagnetism, clickEffect, enableStars } = opts;

    let particles = [];
    let timeouts = [];
    let isHovered = false;
    let memoizedParticles = [];
    let particlesInitialized = false;
    let magnetismTween = null;

    const initializeParticles = () => {
      if (particlesInitialized) return;
      const { width, height } = card.getBoundingClientRect();
      memoizedParticles = Array.from({ length: particleCount }, () =>
        createParticle(Math.random() * width, Math.random() * height)
      );
      particlesInitialized = true;
    };

    const clearAllParticles = () => {
      timeouts.forEach(clearTimeout);
      timeouts = [];
      magnetismTween?.kill();

      particles.forEach(particle => {
        if (hasGsap) {
          gsap.to(particle, {
            scale: 0,
            opacity: 0,
            duration: 0.3,
            ease: 'back.in(1.7)',
            onComplete: () => particle.parentNode?.removeChild(particle)
          });
        } else {
          particle.remove();
        }
      });
      particles = [];
    };

    const animateParticles = () => {
      if (!card || !isHovered) return;
      if (!particlesInitialized) initializeParticles();

      memoizedParticles.forEach((particle, index) => {
        const timeoutId = setTimeout(() => {
          if (!isHovered || !card) return;

          const clone = particle.cloneNode(true);
          card.appendChild(clone);
          particles.push(clone);

          if (hasGsap) {
            gsap.fromTo(clone, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(1.7)' });
            gsap.to(clone, {
              x: (Math.random() - 0.5) * 100,
              y: (Math.random() - 0.5) * 100,
              rotation: Math.random() * 360,
              duration: 2 + Math.random() * 2,
              ease: 'none',
              repeat: -1,
              yoyo: true
            });
            gsap.to(clone, { opacity: 0.3, duration: 1.5, ease: 'power2.inOut', repeat: -1, yoyo: true });
          } else {
            clone.style.opacity = '1';
          }
        }, index * 100);

        timeouts.push(timeoutId);
      });
    };

    const handleMouseEnter = () => {
      isHovered = true;
      if (enableStars) animateParticles();

      if (enableTilt && hasGsap) {
        gsap.to(card, { rotateX: 5, rotateY: 5, duration: 0.3, ease: 'power2.out', transformPerspective: 1000 });
      }
    };

    const handleMouseLeave = () => {
      isHovered = false;
      if (enableStars) clearAllParticles();

      if (hasGsap) {
        if (enableTilt) gsap.to(card, { rotateX: 0, rotateY: 0, duration: 0.3, ease: 'power2.out' });
        if (enableMagnetism) gsap.to(card, { x: 0, y: 0, duration: 0.3, ease: 'power2.out' });
      }
    };

    const handleMouseMove = e => {
      if (!enableTilt && !enableMagnetism) return;
      if (!hasGsap) return;

      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;

      if (enableTilt) {
        const rotateX = ((y - centerY) / centerY) * -10;
        const rotateY = ((x - centerX) / centerX) * 10;
        gsap.to(card, { rotateX, rotateY, duration: 0.1, ease: 'power2.out', transformPerspective: 1000 });
      }

      if (enableMagnetism) {
        const magnetX = (x - centerX) * 0.05;
        const magnetY = (y - centerY) * 0.05;
        magnetismTween = gsap.to(card, { x: magnetX, y: magnetY, duration: 0.3, ease: 'power2.out' });
      }
    };

    const handleClick = e => {
      if (!clickEffect) return;

      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;

      const maxDistance = Math.max(
        Math.hypot(x, y),
        Math.hypot(x - rect.width, y),
        Math.hypot(x, y - rect.height),
        Math.hypot(x - rect.width, y - rect.height)
      );

      const ripple = document.createElement('div');
      ripple.className = 'magic-bento-ripple';
      ripple.style.width = `${maxDistance * 2}px`;
      ripple.style.height = `${maxDistance * 2}px`;
      ripple.style.left = `${x - maxDistance}px`;
      ripple.style.top = `${y - maxDistance}px`;
      ripple.style.background = `radial-gradient(circle, rgba(${glowColor}, 0.4) 0%, rgba(${glowColor}, 0.2) 30%, transparent 70%)`;

      card.appendChild(ripple);

      if (hasGsap) {
        gsap.fromTo(
          ripple,
          { scale: 0, opacity: 1 },
          { scale: 1, opacity: 0, duration: 0.8, ease: 'power2.out', onComplete: () => ripple.remove() }
        );
      } else {
        setTimeout(() => ripple.remove(), 500);
      }
    };

    card.addEventListener('mouseenter', handleMouseEnter);
    card.addEventListener('mouseleave', handleMouseLeave);
    card.addEventListener('mousemove', handleMouseMove);
    card.addEventListener('click', handleClick);
  }

  // -------------------------------------------------------
  // Global spotlight that follows the cursor across the page
  // -------------------------------------------------------
  function attachGlobalSpotlight(container, opts) {
    const { spotlightRadius, glowColor } = opts;

    const spotlight = document.createElement('div');
    spotlight.className = 'magic-bento-spotlight';
    spotlight.style.background = `radial-gradient(circle,
      rgba(${glowColor}, 0.15) 0%,
      rgba(${glowColor}, 0.08) 15%,
      rgba(${glowColor}, 0.04) 25%,
      rgba(${glowColor}, 0.02) 40%,
      rgba(${glowColor}, 0.01) 65%,
      transparent 70%
    )`;
    document.body.appendChild(spotlight);

    const handleMouseMove = e => {
      const rect = container.getBoundingClientRect();
      const mouseInside =
        e.clientX >= rect.left && e.clientX <= rect.right && e.clientY >= rect.top && e.clientY <= rect.bottom;

      const cards = container.querySelectorAll('.magic-bento-card');

      if (!mouseInside) {
        if (hasGsap) gsap.to(spotlight, { opacity: 0, duration: 0.3, ease: 'power2.out' });
        else spotlight.style.opacity = '0';
        cards.forEach(card => card.style.setProperty('--glow-intensity', '0'));
        return;
      }

      const { proximity, fadeDistance } = calculateSpotlightValues(spotlightRadius);
      let minDistance = Infinity;

      cards.forEach(card => {
        const cardRect = card.getBoundingClientRect();
        const centerX = cardRect.left + cardRect.width / 2;
        const centerY = cardRect.top + cardRect.height / 2;
        const distance =
          Math.hypot(e.clientX - centerX, e.clientY - centerY) - Math.max(cardRect.width, cardRect.height) / 2;
        const effectiveDistance = Math.max(0, distance);

        minDistance = Math.min(minDistance, effectiveDistance);

        let glowIntensity = 0;
        if (effectiveDistance <= proximity) {
          glowIntensity = 1;
        } else if (effectiveDistance <= fadeDistance) {
          glowIntensity = (fadeDistance - effectiveDistance) / (fadeDistance - proximity);
        }

        updateCardGlow(card, e.clientX, e.clientY, glowIntensity, spotlightRadius);
      });

      if (hasGsap) {
        gsap.to(spotlight, { left: e.clientX, top: e.clientY, duration: 0.1, ease: 'power2.out' });
      } else {
        spotlight.style.left = `${e.clientX}px`;
        spotlight.style.top = `${e.clientY}px`;
      }

      const targetOpacity =
        minDistance <= proximity
          ? 0.8
          : minDistance <= fadeDistance
            ? ((fadeDistance - minDistance) / (fadeDistance - proximity)) * 0.8
            : 0;

      if (hasGsap) {
        gsap.to(spotlight, {
          opacity: targetOpacity,
          duration: targetOpacity > 0 ? 0.2 : 0.5,
          ease: 'power2.out'
        });
      } else {
        spotlight.style.opacity = String(targetOpacity);
      }
    };

    const handleMouseLeaveDoc = () => {
      container.querySelectorAll('.magic-bento-card').forEach(card => card.style.setProperty('--glow-intensity', '0'));
      if (hasGsap) gsap.to(spotlight, { opacity: 0, duration: 0.3, ease: 'power2.out' });
      else spotlight.style.opacity = '0';
    };

    document.addEventListener('mousemove', handleMouseMove);
    document.addEventListener('mouseleave', handleMouseLeaveDoc);
  }

  // -------------------------------------------------------
  // Init
  // -------------------------------------------------------
  function init() {
    const cards = document.querySelectorAll(CARD_SELECTOR);
    if (!cards.length) return;

    const shouldDisableAnimations = CONFIG.disableAnimations || isMobile();

    cards.forEach(card => {
      card.classList.add('magic-bento-card');
      if (!card.style.position) card.style.position = 'relative';
      card.style.overflow = 'hidden';
      card.style.setProperty('--glow-color', CONFIG.glowColor);

      if (CONFIG.enableBorderGlow) attachBorderGlow(card);

      if (!shouldDisableAnimations) {
        attachCardInteractions(card, CONFIG);
      }
    });

    if (CONFIG.enableSpotlight && !shouldDisableAnimations) {
      const container = document.querySelector('.content') || document.querySelector('.auth-page') || document.body;
      attachGlobalSpotlight(container, CONFIG);
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
