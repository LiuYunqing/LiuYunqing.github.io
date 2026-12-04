(function () {
  'use strict';

  /* 1. Dark / Light Theme Toggle */
  var themeToggle = document.getElementById('theme-toggle');
  if (themeToggle) {
    themeToggle.addEventListener('click', function () {
      var current = document.documentElement.getAttribute('data-theme') || 'light';
      var next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try {
        localStorage.setItem('theme', next);
      } catch (e) {}
    });
  }

  /* 2. Native Greedy Navigation (replaces jQuery greedy-navigation) */
  var nav = document.getElementById('site-nav');
  if (nav) {
    var navBtn = nav.querySelector('button');
    var vlinks = nav.querySelector('.visible-links');
    var hlinks = nav.querySelector('.hidden-links');
    var breaks = [];

    function updateNav() {
      if (!navBtn || !vlinks || !hlinks) return;
      var availableSpace = navBtn.classList.contains('hidden')
        ? nav.offsetWidth
        : nav.offsetWidth - navBtn.offsetWidth - 16;

      if (vlinks.scrollWidth > availableSpace && vlinks.children.length > 1) {
        breaks.push(vlinks.scrollWidth);
        hlinks.insertBefore(vlinks.lastElementChild, hlinks.firstElementChild);
        if (navBtn.classList.contains('hidden')) {
          navBtn.classList.remove('hidden');
        }
        updateNav();
      } else if (breaks.length > 0 && availableSpace > breaks[breaks.length - 1] && hlinks.children.length > 0) {
        vlinks.appendChild(hlinks.firstElementChild);
        breaks.pop();
        updateNav();
      }

      if (hlinks.children.length === 0) {
        navBtn.classList.add('hidden');
        hlinks.classList.add('hidden');
        navBtn.classList.remove('close');
      } else {
        navBtn.classList.remove('hidden');
      }
    }

    if (navBtn && hlinks) {
      navBtn.addEventListener('click', function (e) {
        e.stopPropagation();
        hlinks.classList.toggle('hidden');
        navBtn.classList.toggle('close');
      });

      document.addEventListener('click', function (e) {
        if (!nav.contains(e.target)) {
          hlinks.classList.add('hidden');
          navBtn.classList.remove('close');
        }
      });
    }

    window.addEventListener('resize', updateNav);
    window.addEventListener('load', updateNav);
    updateNav();
  }

  /* 3. Mobile Sidebar Links Toggle (replaces jQuery author-urls dropdown) */
  var urlsWrapper = document.querySelector('.author__urls-wrapper');
  if (urlsWrapper) {
    var mobileLinksBtn = urlsWrapper.querySelector('button');
    var urlsList = urlsWrapper.querySelector('.author__urls');
    if (mobileLinksBtn && urlsList) {
      mobileLinksBtn.addEventListener('click', function (e) {
        e.stopPropagation();
        urlsList.classList.toggle('is-open');
        mobileLinksBtn.classList.toggle('open');
      });

      document.addEventListener('click', function (e) {
        if (!urlsWrapper.contains(e.target)) {
          urlsList.classList.remove('is-open');
          mobileLinksBtn.classList.remove('open');
        }
      });
    }
  }

  /* 4. Publications Filter (Selected / All + Topic Pills) */
  var pubList = document.getElementById('pub-list');
  if (pubList) {
    var cards = Array.prototype.slice.call(pubList.querySelectorAll('.pub-card'));
    var modeButtons = Array.prototype.slice.call(document.querySelectorAll('[data-pub-mode]'));
    var topicButtons = Array.prototype.slice.call(document.querySelectorAll('[data-pub-topic]'));
    var activeMode = 'selected';
    var activeTopic = 'all';

    function applyFilter() {
      cards.forEach(function (card) {
        var isSelected = card.getAttribute('data-selected') === 'true';
        var topic = card.getAttribute('data-topic');
        var modeMatch = activeMode === 'all' || isSelected;
        var topicMatch = activeTopic === 'all' || topic === activeTopic;
        card.classList.toggle('is-hidden', !(modeMatch && topicMatch));
      });
    }

    modeButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeMode = btn.getAttribute('data-pub-mode');
        if (activeMode === 'selected') {
          activeTopic = 'all';
          topicButtons.forEach(function (t) {
            t.classList.toggle('is-active', t.getAttribute('data-pub-topic') === 'all');
          });
        }
        modeButtons.forEach(function (b) {
          var isCurrent = b === btn;
          b.classList.toggle('is-active', isCurrent);
          b.setAttribute('aria-selected', isCurrent ? 'true' : 'false');
        });
        applyFilter();
      });
    });

    topicButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeTopic = btn.getAttribute('data-pub-topic');
        if (activeTopic !== 'all' && activeMode === 'selected') {
          activeMode = 'all';
          modeButtons.forEach(function (b) {
            var isAll = b.getAttribute('data-pub-mode') === 'all';
            b.classList.toggle('is-active', isAll);
            b.setAttribute('aria-selected', isAll ? 'true' : 'false');
          });
        }
        topicButtons.forEach(function (b) {
          b.classList.toggle('is-active', b === btn);
        });
        applyFilter();
      });
    });

    applyFilter();
  }

  /* 5. Deferred ClustrMaps Globe (Desktop only, after page load) */
  var globeHost = document.querySelector('[data-clustrmaps-src]');
  if (globeHost) {
    function mountGlobe() {
      if (window.innerWidth < 1024 || globeHost.dataset.loaded === 'true') return;
      globeHost.dataset.loaded = 'true';
      var script = document.createElement('script');
      script.type = 'text/javascript';
      script.id = 'clstr_globe';
      script.async = true;
      script.src = globeHost.getAttribute('data-clustrmaps-src');
      globeHost.appendChild(script);
    }

    window.addEventListener('load', function () {
      if ('requestIdleCallback' in window) {
        window.requestIdleCallback(mountGlobe, { timeout: 2500 });
      } else {
        setTimeout(mountGlobe, 800);
      }
    });
  }

  /* 6. Global Delegated Click & Keyboard Handlers */
  document.addEventListener('click', function (e) {
    /* BibTeX Toggle */
    var toggleBtn = e.target.closest('[data-bibtex-toggle]');
    if (toggleBtn) {
      var targetId = toggleBtn.getAttribute('data-bibtex-toggle');
      var panel = document.getElementById(targetId);
      if (panel) {
        var isHidden = panel.hasAttribute('hidden');
        if (isHidden) {
          panel.removeAttribute('hidden');
          toggleBtn.setAttribute('aria-expanded', 'true');
        } else {
          panel.setAttribute('hidden', '');
          toggleBtn.setAttribute('aria-expanded', 'false');
        }
      }
      return;
    }

    /* Copy BibTeX */
    var copyBtn = e.target.closest('[data-copy-target]');
    if (copyBtn) {
      var codeEl = document.getElementById(copyBtn.getAttribute('data-copy-target'));
      if (codeEl) {
        copyText(codeEl.textContent.trim(), function () {
          var original = copyBtn.innerHTML;
          copyBtn.classList.add('is-copied');
          copyBtn.innerHTML = '<i class="fas fa-check" aria-hidden="true"></i> Copied';
          setTimeout(function () {
            copyBtn.classList.remove('is-copied');
            copyBtn.innerHTML = original;
          }, 1800);
        });
      }
      return;
    }

    /* Copy Email */
    var emailBtn = e.target.closest('[data-copy-email]');
    if (emailBtn) {
      triggerCopyEmail(emailBtn);
    }
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') {
      var emailBtn = e.target.closest('[data-copy-email]');
      if (emailBtn) {
        e.preventDefault();
        triggerCopyEmail(emailBtn);
      }
    }
  });

  function triggerCopyEmail(emailBtn) {
    var email = emailBtn.getAttribute('data-copy-email');
    copyText(email, function () {
      var original = emailBtn.innerHTML;
      emailBtn.classList.add('is-copied');
      emailBtn.innerHTML = '<i class="fas fa-check" aria-hidden="true"></i>';
      setTimeout(function () {
        emailBtn.classList.remove('is-copied');
        emailBtn.innerHTML = original;
      }, 1800);
    });
  }

  function copyText(text, onSuccess) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(onSuccess).catch(function () {
        fallbackCopy(text, onSuccess);
      });
    } else {
      fallbackCopy(text, onSuccess);
    }
  }

  function fallbackCopy(text, onSuccess) {
    var textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    try {
      document.execCommand('copy');
      if (onSuccess) onSuccess();
    } catch (e) {}
    document.body.removeChild(textarea);
  }
})();
