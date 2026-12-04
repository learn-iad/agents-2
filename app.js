(function () {
  const STORAGE_KEY = 'agents-rf-desk-v3';
  const CHAR_BOSS_SVG = 'characters/boss.svg';
  const CHAR_ROBOT_SVG = 'characters/robot.svg';

  const els = {
    bossFigure: document.getElementById('bossFigure'),
    maxFigure: document.getElementById('maxFigure'),
    phaseIntro: document.getElementById('phaseIntro'),
    phaseDesk: document.getElementById('phaseDesk'),
    phaseFinish: document.getElementById('phaseFinish'),
    workstation: document.getElementById('workstation'),
    deskScene: document.getElementById('phaseDesk'),
    dock: document.getElementById('dock'),
    desktop: document.getElementById('desktop'),
    maxPeek: document.getElementById('maxPeek'),
    maxHelp: document.getElementById('maxHelp'),
    maxHelpText: document.getElementById('maxHelpText'),
    bossOverlay: document.getElementById('bossOverlay'),
    bossText: document.getElementById('bossText'),
    btnMissionStart: document.getElementById('btnMissionStart'),
    agentWindow: document.getElementById('agentWindow'),
    agentWindowTitle: document.getElementById('agentWindowTitle'),
    agentWindowIcon: document.getElementById('agentWindowIcon'),
    fakeStatus: document.getElementById('fakeStatus'),
    decoWindow: document.getElementById('decoWindow'),
    decoWindowTitle: document.getElementById('decoWindowTitle'),
    decoWindowBody: document.getElementById('decoWindowBody'),
    distractionModal: document.getElementById('distractionModal'),
    distractionText: document.getElementById('distractionText'),
    btnDistractionOk: document.getElementById('btnDistractionOk'),
    xpValue: document.getElementById('xpValue'),
    levelName: document.getElementById('levelName'),
    missionNum: document.getElementById('missionNum'),
    missionTotal: document.getElementById('missionTotal'),
    menubarClock: document.getElementById('menubarClock'),
    toast: document.getElementById('toast'),
    confetti: document.getElementById('confetti'),
    finishSummary: document.getElementById('finishSummary'),
    finishMaxLine: document.getElementById('finishMaxLine'),
    brandBadge: document.getElementById('brandBadge'),
    brandBadgeBar: document.getElementById('brandBadgeBar'),
    brandBadgeText: document.getElementById('brandBadgeText'),
    pageTitle: document.getElementById('pageTitle'),
    pageSubtitle: document.getElementById('pageSubtitle'),
  };

  let state = loadState();
  let missionIndex = state.completed ? 0 : state.missionIndex || 0;
  let inputLocked = true;
  let missionActive = false;
  let hintLevel = 0;
  let distractionClicks = 0;
  let distractionTimer = null;
  let distractionShown = false;
  let toastTimer = null;
  let typeTimer = null;
  let offerTimer = null;

  function loadState() {
    const base = { xp: 0, missionIndex: 0, correctCount: 0, completed: false };
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const saved = { ...base, ...JSON.parse(raw) };
        saved.missionIndex = Math.min(saved.missionIndex || 0, BOSS_MISSIONS.length);
        saved.xp = Math.min(saved.xp || 0, EXERCISE_META.maxXp);
        return saved;
      }
    } catch (_) {}
    return base;
  }

  function saveState() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  }

  function getLevel(xp) {
    let name = LEVELS[0].name;
    for (const l of LEVELS) {
      if (xp >= l.minXp) name = l.name;
    }
    return name;
  }

  function showToast(msg) {
    els.toast.textContent = msg;
    els.toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => els.toast.classList.remove('show'), 2400);
  }

  function getCourseProgressPct() {
    const start = EXERCISE_META.courseStepStart ?? 88;
    const span = 100 - start;
    if (state.completed) return 100;
    const moduleRatio = EXERCISE_META.maxXp > 0 ? Math.min(1, state.xp / EXERCISE_META.maxXp) : 0;
    return Math.min(100, Math.round(start + moduleRatio * span));
  }

  function updateCourseBadge() {
    if (!els.brandBadge) return;
    const start = EXERCISE_META.courseStepStart ?? 88;
    const pct = getCourseProgressPct();
    const label = `${pct}%`;
    const tasksDone = state.completed ? BOSS_MISSIONS.length : Math.min(missionIndex, BOSS_MISSIONS.length);
    const prev = Number(els.brandBadge.dataset.pct || start);

    if (els.brandBadgeText) els.brandBadgeText.textContent = label;
    else els.brandBadge.textContent = label;

    els.brandBadge.dataset.pct = String(pct);
    els.brandBadge.style.setProperty('--badge-pct', String(pct));
    els.brandBadge.setAttribute('aria-valuenow', String(pct));
    els.brandBadge.setAttribute('aria-valuemin', String(start));
    els.brandBadge.title = `Прогресс модуля: ${pct}% · задачи ${tasksDone} / ${BOSS_MISSIONS.length} · ${state.xp} XP`;

    if (els.brandBadgeBar) {
      const span = 100 - start;
      const fill = span > 0 ? ((pct - start) / span) * 100 : 100;
      els.brandBadgeBar.style.width = `${Math.min(100, Math.max(0, fill))}%`;
    }

    if (pct > prev) {
      els.brandBadge.classList.remove('is-updated');
      void els.brandBadge.offsetWidth;
      els.brandBadge.classList.add('is-updated');
    }
  }

  function updateHud() {
    if (els.xpValue) els.xpValue.textContent = state.xp;
    if (els.levelName) els.levelName.textContent = getLevel(state.xp);
    if (els.missionNum) els.missionNum.textContent = String(Math.min(missionIndex + 1, BOSS_MISSIONS.length));
    if (els.missionTotal) els.missionTotal.textContent = String(BOSS_MISSIONS.length);
    updateCourseBadge();
    if (els.pageTitle) els.pageTitle.textContent = EXERCISE_META.title;
    if (els.pageSubtitle) els.pageSubtitle.textContent = EXERCISE_META.subtitle;
  }

  function addXp(amount, reason) {
    if (!amount) return;
    state.xp = Math.min(EXERCISE_META.maxXp, state.xp + amount);
    saveState();
    updateHud();
    if (reason) showToast(`+${amount} XP · ${reason}`);
  }

  function missionCorrect(mission, agentId) {
    if (mission.acceptAny) return Boolean(AGENTS[agentId]);
    if (mission.agent === agentId) return true;
    if (mission.acceptAlso && mission.acceptAlso.includes(agentId)) return true;
    return false;
  }

  const ICON_SVG = {
    pc: '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="8" width="36" height="24" rx="2" fill="#5b9bd5"/><rect x="18" y="34" width="12" height="4" fill="#8fa3b8"/><rect x="12" y="38" width="24" height="3" rx="1" fill="#c8d2dc"/></svg>',
    trash: '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M16 14h16l-1.5 26h-13z" fill="#9aa5b1"/><rect x="14" y="10" width="20" height="4" rx="1" fill="#b8c2cc"/></svg>',
    folder: '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 16h14l4 4h14v22H8z" fill="#f4c542"/><path d="M8 16h14l4 4h14v4H8z" fill="#e8b020"/></svg>',
  };

  function renderWinDesktop() {
    els.desktop.innerHTML = '';
    DESKTOP_DECOYS.forEach((item, i) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'win-icon';
      btn.dataset.deco = item.id;
      btn.style.setProperty('--row', String(Math.floor(i / 2)));
      btn.style.setProperty('--col', String(i % 2));
      btn.innerHTML = `${ICON_SVG[item.type] || ICON_SVG.folder}<span>${item.label}</span>`;
      btn.addEventListener('click', () => onDecoClick(item));
      els.desktop.appendChild(btn);
    });
  }

  function renderDock() {
    els.dock.innerHTML = '';
    Object.values(AGENTS).forEach((agent) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'dock-item';
      btn.dataset.agent = agent.id;
      btn.setAttribute('aria-label', `Открыть ${agent.name}`);
      const initial = agent.name.charAt(0);
      btn.innerHTML = `
        <span class="dock-icon-wrap" style="--accent:${agent.color}">
          <img src="${agent.logo}" alt="" width="36" height="36" loading="lazy" decoding="async"
            onerror="this.replaceWith(Object.assign(document.createElement('span'),{className:'dock-fallback',textContent:'${initial}',style:'font-weight:800;font-size:1.1rem;color:${agent.color}'}))" />
        </span>
        <span class="dock-label">${agent.name}</span>`;
      btn.addEventListener('click', () => onAgentPick(agent.id, btn));
      els.dock.appendChild(btn);
    });
  }

  function lockDock(lock) {
    inputLocked = lock;
    els.dock?.querySelectorAll('.dock-item').forEach((b) => {
      b.disabled = lock;
    });
  }

  function isBossPresent() {
    return !!(els.bossOverlay && !els.bossOverlay.hidden);
  }

  function clearDistractionTimer() {
    clearTimeout(distractionTimer);
    distractionTimer = null;
  }

  function resetDistraction() {
    distractionClicks = 0;
    clearDistractionTimer();
    if (!missionActive || isBossPresent()) return;
    distractionTimer = setTimeout(maybeNudgeDistraction, DISTRACTION.idleMs);
  }

  function maybeNudgeDistraction() {
    if (!missionActive || distractionShown || isBossPresent()) return;
    showDistractionModal();
  }

  function openDecoWindow(item) {
    const texts = {
      pc: 'Локальный диск (C:). Учебные агенты — в доке внизу экрана.',
      trash: 'Корзина пуста. Удалённые файлы не восстановить одним кликом.',
      folder: `Папка «${item.label}». Для поручения начальника откройте ярлык агента в доке.`,
    };
    if (!els.decoWindow) return;
    els.decoWindowTitle.textContent = item.label;
    els.decoWindowBody.textContent = texts[item.type] || texts.folder;
    els.decoWindow.hidden = false;
    els.decoWindow.classList.add('is-open');
  }

  function onDecoClick(item) {
    if (isBossPresent()) return;

    if (!missionActive) {
      openDecoWindow(item);
      showToast('Сначала прочитайте поручение и нажмите «Приступить к работе»');
      return;
    }

    distractionClicks += 1;
    clearDistractionTimer();
    distractionTimer = setTimeout(maybeNudgeDistraction, DISTRACTION.idleMs);
    openDecoWindow(item);

    if (distractionClicks >= DISTRACTION.maxClicks) {
      showDistractionModal();
    }
  }

  function showDistractionModal() {
    if (distractionShown || !missionActive || isBossPresent()) return;
    distractionShown = true;
    if (els.distractionText) els.distractionText.textContent = DISTRACTION.message;
    if (els.distractionModal) {
      els.distractionModal.hidden = false;
      els.distractionModal.classList.add('is-open');
    }
    els.decoWindow?.classList.remove('is-open');
    if (els.decoWindow) els.decoWindow.hidden = true;
  }

  function closeDistractionModal() {
    distractionShown = false;
    if (els.distractionModal) {
      els.distractionModal.hidden = true;
      els.distractionModal.classList.remove('is-open');
    }
    resetDistraction();
    if (missionActive) {
      showToast('Выберите агента в доке внизу экрана');
      els.maxPeek?.classList.add('is-pulse');
    }
  }

  function typeBossLine(fullText, onDone) {
    clearInterval(typeTimer);
    els.bossText.textContent = '';
    els.bossOverlay?.classList.add('is-speaking');
    if (els.btnMissionStart) els.btnMissionStart.disabled = true;

    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduced) {
      els.bossText.textContent = fullText;
      els.bossOverlay?.classList.remove('is-speaking');
      if (els.btnMissionStart) els.btnMissionStart.disabled = false;
      onDone?.();
      return;
    }

    let i = 0;
    typeTimer = setInterval(() => {
      i += 1;
      els.bossText.textContent = fullText.slice(0, i);
      if (i >= fullText.length) {
        clearInterval(typeTimer);
        els.bossOverlay?.classList.remove('is-speaking');
        if (els.btnMissionStart) els.btnMissionStart.disabled = false;
        onDone?.();
      }
    }, 22);
  }

  function showBossMission() {
    const mission = BOSS_MISSIONS[missionIndex];
    missionActive = false;
    hintLevel = 0;
    lockDock(true);
    distractionClicks = 0;
    closeDistractionModal();
    clearDistractionTimer();
    hideMaxHelp();
    els.maxPeek?.classList.remove('is-pulse');
    els.decoWindow?.classList.remove('is-open');
    if (els.decoWindow) els.decoWindow.hidden = true;
    els.agentWindow?.classList.remove('is-open');
    if (els.agentWindow) els.agentWindow.hidden = true;

    document.body.classList.add('boss-active');
    if (els.bossOverlay) {
      els.bossOverlay.hidden = false;
      void els.bossOverlay.offsetWidth;
      els.bossOverlay.classList.add('is-visible');
    }

    typeBossLine(mission.boss, () => {
      /* кнопка включается в typeBossLine */
    });
    updateHud();
  }

  function beginWorkAfterBoss() {
    if (els.bossOverlay) {
      els.bossOverlay.classList.remove('is-visible');
      setTimeout(() => {
        els.bossOverlay.hidden = true;
      }, 450);
    }
    document.body.classList.remove('boss-active');
    missionActive = true;
    lockDock(false);
    resetDistraction();
    showMaxHelp(ROBOT_LINES.peek, true);
    startOfferLoop();
  }

  function startOfferLoop() {
    clearInterval(offerTimer);
    offerTimer = setInterval(() => {
      if (!missionActive || isBossPresent()) return;
      if (els.maxHelp && !els.maxHelp.hidden) return;
      showMaxHelp(ROBOT_LINES.peek, true);
    }, 12000);
  }

  function startMission() {
    if (missionIndex >= BOSS_MISSIONS.length) {
      finishGame();
      return;
    }
    showBossMission();
  }

  function onAgentPick(agentId, btn) {
    if (inputLocked || !missionActive) return;
    const mission = BOSS_MISSIONS[missionIndex];
    lockDock(true);
    hideMaxHelp();
    els.decoWindow?.classList.remove('is-open');
    if (els.decoWindow) els.decoWindow.hidden = true;

    if (missionCorrect(mission, agentId)) {
      btn.classList.add('is-correct-pick');
      els.maxPeek?.classList.add('is-happy');
      openAgentWindow(agentId, () => {
        addXp(mission.xp, AGENTS[agentId].name);
        state.correctCount = (state.correctCount || 0) + 1;
        missionActive = false;
        missionIndex += 1;
        state.missionIndex = missionIndex;
        saveState();
        updateHud();
        fireConfetti();
        btn.classList.remove('is-correct-pick');
        els.maxPeek?.classList.remove('is-happy', 'is-pulse');
        setTimeout(startMission, 500);
      });
    } else {
      btn.classList.add('is-wrong-pick');
      els.maxPeek?.classList.add('is-wrong');
      showToast('Не тот агент');
      showMaxHelp(ROBOT_LINES.wrong, true);
      setTimeout(() => {
        btn.classList.remove('is-wrong-pick');
        els.maxPeek?.classList.remove('is-wrong');
        lockDock(false);
      }, 700);
    }
  }

  function openAgentWindow(agentId, onDone) {
    const agent = AGENTS[agentId];
    if (!els.agentWindow) {
      onDone?.();
      return;
    }
    els.agentWindow.hidden = false;
    els.agentWindowTitle.textContent = agent.name;
    els.agentWindowIcon.src = agent.logo;
    els.agentWindowIcon.alt = agent.name;
    els.fakeStatus.textContent = `Запускаем ${agent.name}…`;
    els.agentWindow.classList.add('is-open');

    setTimeout(() => {
      els.fakeStatus.textContent = 'Агент готов к задаче (учебный режим).';
    }, 900);

    setTimeout(() => {
      els.agentWindow.classList.remove('is-open');
      els.agentWindow.hidden = true;
      onDone?.();
    }, 1800);
  }

  function showMaxHelp(text, autoHide) {
    if (!els.maxHelp || !els.maxHelpText) return;
    els.maxHelpText.textContent = text;
    els.maxHelp.hidden = false;
    els.maxPeek?.classList.add('is-offering');
    els.maxPeek?.setAttribute('aria-expanded', 'true');
    clearTimeout(showMaxHelp._t);
    if (autoHide) showMaxHelp._t = setTimeout(hideMaxHelp, 5500);
  }

  function hideMaxHelp() {
    if (els.maxHelp) els.maxHelp.hidden = true;
    els.maxPeek?.classList.remove('is-offering');
    els.maxPeek?.setAttribute('aria-expanded', 'false');
  }

  function onMaxPeekClick() {
    if (els.bossOverlay && !els.bossOverlay.hidden) return;
    const mission = BOSS_MISSIONS[missionIndex];
    if (!mission?.nudges?.length) {
      showMaxHelp(ROBOT_LINES.peek);
      return;
    }
    const idx = Math.min(hintLevel, mission.nudges.length - 1);
    showMaxHelp(mission.nudges[idx]);
    hintLevel += 1;
    els.maxPeek?.classList.add('is-talking');
    setTimeout(() => els.maxPeek?.classList.remove('is-talking'), 600);
  }

  function startDesk() {
    els.phaseIntro.hidden = true;
    document.body.classList.remove('intro-open');
    els.phaseDesk.hidden = false;
    if (els.phaseFinish) els.phaseFinish.hidden = true;
    renderWinDesktop();
    renderDock();
    updateClock();
    setInterval(updateClock, 30000);

    missionIndex = state.completed ? 0 : state.missionIndex || 0;
    if (missionIndex >= BOSS_MISSIONS.length) missionIndex = 0;
    state.xp = Math.min(state.xp, EXERCISE_META.maxXp);

  }

  function updateClock() {
    const d = new Date();
    const h = String(d.getHours()).padStart(2, '0');
    const m = String(d.getMinutes()).padStart(2, '0');
    if (els.menubarClock) els.menubarClock.textContent = `${h}:${m}`;
  }

  function finishGame() {
    state.completed = true;
    missionActive = false;
    saveState();
    updateHud();
    els.phaseDesk.hidden = true;
    els.phaseFinish.hidden = false;
    const total = BOSS_MISSIONS.length;
    const correct = state.correctCount || 0;
    els.finishSummary.textContent = `Вы набрали ${state.xp} из ${EXERCISE_META.maxXp} XP. Верных выборов: ${correct} / ${total}. Уровень: ${getLevel(state.xp)}.`;
    els.finishMaxLine.textContent = ROBOT_LINES.finish;
    fireConfetti();
  }

  function fireConfetti() {
    const canvas = els.confetti;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    const pieces = Array.from({ length: 60 }, () => ({
      x: Math.random() * canvas.width,
      y: -20 - Math.random() * 80,
      r: 3 + Math.random() * 4,
      c: ['#3dffa8', '#d4af37', '#6157e7', '#21a038'][Math.floor(Math.random() * 4)],
      vy: 2 + Math.random() * 3,
      vx: -2 + Math.random() * 4,
    }));
    let frame = 0;
    function draw() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      pieces.forEach((p) => {
        p.y += p.vy;
        p.x += p.vx;
        ctx.fillStyle = p.c;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      });
      frame += 1;
      if (frame < 90) requestAnimationFrame(draw);
      else ctx.clearRect(0, 0, canvas.width, canvas.height);
    }
    draw();
  }

  async function inlineSvg(container, url) {
    if (!container) return;
    try {
      const res = await fetch(url);
      if (!res.ok) throw new Error(String(res.status));
      container.innerHTML = await res.text();
    } catch (_) {
      container.innerHTML = `<img src="${url}" alt="">`;
    }
  }

  function loadCharacters() {
    return Promise.all([
      inlineSvg(els.bossFigure, CHAR_BOSS_SVG),
      inlineSvg(els.maxFigure, CHAR_ROBOT_SVG),
    ]);
  }

  function bootstrap() {
    updateHud();
    loadCharacters();

    els.brandBadge?.addEventListener('click', () => {
      const pct = getCourseProgressPct();
      const tasksDone = state.completed ? BOSS_MISSIONS.length : Math.min(missionIndex, BOSS_MISSIONS.length);
      showToast(`Курс: ${pct}% · задачи ${tasksDone} / ${BOSS_MISSIONS.length}`);
    });

    els.btnMissionStart?.addEventListener('click', beginWorkAfterBoss);
    els.maxPeek?.addEventListener('click', onMaxPeekClick);
    els.btnDistractionOk?.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      closeDistractionModal();
    });
    els.distractionModal?.addEventListener('click', (e) => {
      if (e.target === els.distractionModal) closeDistractionModal();
    });

    document.getElementById('btnStart')?.addEventListener('click', () => {
      state.missionIndex = 0;
      state.correctCount = 0;
      state.completed = false;
      saveState();
      startDesk();
      startMission();
    });

    document.getElementById('btnRetry')?.addEventListener('click', () => {
      localStorage.removeItem(STORAGE_KEY);
      location.reload();
    });

    if (!state.completed) {
      document.body.classList.add('intro-open');
      els.phaseDesk.hidden = false;
      renderWinDesktop();
      renderDock();
      updateClock();
    }

    if (state.completed) {
      els.phaseIntro.hidden = true;
      document.body.classList.remove('intro-open');
      els.phaseFinish.hidden = false;
      els.finishSummary.textContent = `Вы набрали ${state.xp} из ${EXERCISE_META.maxXp} XP. Уровень: ${getLevel(state.xp)}.`;
      els.finishMaxLine.textContent = ROBOT_LINES.finish;
    }
  }

  bootstrap();
})();