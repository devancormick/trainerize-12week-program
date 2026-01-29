/**
 * Trainerize 12-Week Program — Frontend Utilities
 *
 * Provides UI helpers for rendering program data in a web interface,
 * filtering workouts by fitness level, and displaying coaching cues.
 */

const LEVELS = ['beginner', 'intermediate', 'advanced'];

/**
 * Render a single exercise card into a given DOM container.
 *
 * @param {HTMLElement} container
 * @param {Object} exerciseItem  - item from program.json (exercise_id, sets, reps, rest)
 * @param {Object} exerciseData  - full exercise object from exercises.json
 * @param {string} level         - 'beginner' | 'intermediate' | 'advanced'
 */
function renderExerciseCard(container, exerciseItem, exerciseData, level = 'intermediate') {
  const card = document.createElement('div');
  card.className = 'exercise-card';

  let displayName = exerciseData.name;
  if (level === 'beginner' && exerciseData.beginner_alternative) {
    displayName += ` <span class="alt">(or ${exerciseData.beginner_alternative})</span>`;
  } else if (level === 'advanced' && exerciseData.advanced_variation) {
    displayName += ` <span class="advanced-tag">[${exerciseData.advanced_variation}]</span>`;
  }

  const muscles = (exerciseData.muscle_groups || []).join(', ');
  const cues = (exerciseData.coaching_cues || [])
    .map(c => `<li>${c}</li>`)
    .join('');
  const mistakes = (exerciseData.common_mistakes || [])
    .slice(0, 2)
    .map(m => `<li class="mistake">${m}</li>`)
    .join('');

  card.innerHTML = `
    <div class="exercise-header">
      <h3 class="exercise-name">${displayName}</h3>
      <span class="muscle-tag">${muscles}</span>
    </div>
    <div class="exercise-meta">
      <span>Sets: <strong>${exerciseItem.sets}</strong></span>
      <span>Reps: <strong>${exerciseItem.reps}</strong></span>
      <span>Rest: <strong>${exerciseItem.rest}</strong></span>
    </div>
    ${exerciseData.video_url ? `
    <a class="video-link" href="${exerciseData.video_url}" target="_blank" rel="noopener">
      Watch Demo
    </a>` : ''}
    <div class="cues-section">
      <h4>Coaching Cues</h4>
      <ul>${cues}</ul>
    </div>
    ${mistakes ? `
    <div class="mistakes-section">
      <h4>Common Mistakes</h4>
      <ul>${mistakes}</ul>
    </div>` : ''}
  `;

  container.appendChild(card);
}

/**
 * Render a full workout block (a day's exercises).
 *
 * @param {HTMLElement} container
 * @param {Object} workout     - workout object from program.json
 * @param {Object} exercises   - map of exercise_id -> exercise object
 * @param {string} level
 */
function renderWorkout(container, workout, exercises, level = 'intermediate') {
  const section = document.createElement('section');
  section.className = 'workout-section';

  const header = document.createElement('h2');
  header.textContent = `${workout.day} — ${workout.name}`;
  section.appendChild(header);

  for (const item of workout.exercises) {
    const ex = exercises[item.exercise_id];
    if (!ex) {
      console.warn(`Exercise not found: ${item.exercise_id}`);
      continue;
    }
    renderExerciseCard(section, item, ex, level);
  }

  container.appendChild(section);
}

/**
 * Render a full week of workouts.
 *
 * @param {HTMLElement} container
 * @param {Object} weekData    - week object from program.json
 * @param {Object} exercises   - exercise map
 * @param {string} level
 */
function renderWeek(container, weekData, exercises, level = 'intermediate') {
  const weekEl = document.createElement('div');
  weekEl.className = 'week-block';

  const title = document.createElement('h1');
  title.textContent = `Week ${weekData.week} — ${weekData.theme}`;
  weekEl.appendChild(title);

  for (const workout of weekData.workouts) {
    renderWorkout(weekEl, workout, exercises, level);
  }

  container.appendChild(weekEl);
}

/**
 * Initialize the program viewer on page load.
 * Expects #program-container in the DOM and a level selector #level-select.
 */
async function initProgramViewer() {
  const container = document.getElementById('program-container');
  const levelSelect = document.getElementById('level-select');

  if (!container) return;

  LEVELS.forEach(lvl => {
    const option = document.createElement('option');
    option.value = lvl;
    option.textContent = lvl.charAt(0).toUpperCase() + lvl.slice(1);
    if (lvl === 'intermediate') option.selected = true;
    levelSelect?.appendChild(option);
  });

  const [programRes, exercisesRes] = await Promise.all([
    fetch('./src/data/program.json'),
    fetch('./src/data/exercises.json'),
  ]);

  const programData = await programRes.json();
  const exercisesData = await exercisesRes.json();

  const exercises = {};
  for (const ex of exercisesData.exercises) {
    exercises[ex.id] = ex;
  }

  function renderProgram(level) {
    container.innerHTML = '';
    for (const week of programData.weeks) {
      renderWeek(container, week, exercises, level);
    }
  }

  renderProgram(levelSelect?.value || 'intermediate');

  levelSelect?.addEventListener('change', () => {
    renderProgram(levelSelect.value);
  });
}

document.addEventListener('DOMContentLoaded', initProgramViewer);

export { renderExerciseCard, renderWorkout, renderWeek, initProgramViewer };
