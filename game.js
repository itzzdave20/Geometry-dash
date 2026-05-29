const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const overlay = document.getElementById("overlay");
const playButton = document.getElementById("playButton");
const soundButton = document.getElementById("soundButton");
const message = document.getElementById("message");
const scoreEl = document.getElementById("score");
const bestEl = document.getElementById("best");
const music = document.getElementById("music");

const storageKey = "geometric-dash-best";
let best = Number(localStorage.getItem(storageKey) || 0);
let width = 0;
let height = 0;
let scale = 1;
let groundY = 0;
let running = false;
let gameOver = false;
let audioWanted = true;
let lastTime = 0;
let spawnTimer = 0;
let boostTimer = 0;
let score = 0;
let speed = 420;
let shake = 0;

const player = {
  x: 120,
  y: 0,
  size: 42,
  vy: 0,
  angle: 0,
  grounded: true,
  color: "#ffd34f"
};

let obstacles = [];
let boosts = [];
let particles = [];
let stars = [];

function resize() {
  const dpr = Math.max(1, Math.min(window.devicePixelRatio || 1, 2));
  width = window.innerWidth;
  height = window.innerHeight;
  canvas.width = Math.floor(width * dpr);
  canvas.height = Math.floor(height * dpr);
  canvas.style.width = `${width}px`;
  canvas.style.height = `${height}px`;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  scale = Math.max(0.78, Math.min(width / 900, height / 560));
  groundY = Math.round(height * 0.78);
  player.size = 42 * scale;
  player.x = Math.max(82, width * 0.16);
  if (player.grounded) player.y = groundY - player.size;
  buildStars();
}

function buildStars() {
  stars = Array.from({ length: Math.ceil(width / 18) }, () => ({
    x: Math.random() * width,
    y: Math.random() * groundY * 0.72,
    r: Math.random() * 1.8 + 0.4,
    a: Math.random() * 0.55 + 0.2
  }));
}

function reset() {
  running = true;
  gameOver = false;
  score = 0;
  speed = 420 * scale;
  spawnTimer = 0;
  boostTimer = 1.8;
  shake = 0;
  obstacles = [];
  boosts = [];
  particles = [];
  player.y = groundY - player.size;
  player.vy = 0;
  player.angle = 0;
  player.grounded = true;
  player.color = "#ffd34f";
  overlay.classList.add("is-hidden");
  playMusic();
}

function jump() {
  if (!running || gameOver) {
    reset();
    return;
  }
  if (!player.grounded) return;
  player.vy = -760 * scale;
  player.grounded = false;
  burst(player.x + player.size * 0.5, player.y + player.size, "#ffd34f", 8);
}

function spawnObstacle() {
  const tall = Math.random() > 0.72;
  const size = (tall ? 56 : 42) * scale;
  obstacles.push({
    x: width + 40,
    y: groundY - size,
    w: size,
    h: size,
    type: tall ? "block" : "spike"
  });
}

function spawnBoost() {
  boosts.push({
    x: width + 60,
    y: groundY - (130 + Math.random() * 80) * scale,
    r: 15 * scale,
    pulse: 0
  });
}

function update(dt) {
  if (!running) return;
  score += dt * 10;
  speed += dt * 7 * scale;
  spawnTimer -= dt;
  boostTimer -= dt;
  shake = Math.max(0, shake - dt * 20);

  if (spawnTimer <= 0) {
    spawnObstacle();
    spawnTimer = Math.max(0.65, 1.45 - score / 900) + Math.random() * 0.55;
  }

  if (boostTimer <= 0) {
    spawnBoost();
    boostTimer = 5.5 + Math.random() * 4;
  }

  player.vy += 2100 * scale * dt;
  player.y += player.vy * dt;
  player.angle += (player.grounded ? 0 : 8.4) * dt;

  if (player.y >= groundY - player.size) {
    player.y = groundY - player.size;
    player.vy = 0;
    player.grounded = true;
    player.angle = Math.round(player.angle / (Math.PI / 2)) * (Math.PI / 2);
  }

  for (const item of [...obstacles, ...boosts]) item.x -= speed * dt;
  obstacles = obstacles.filter((item) => item.x + item.w > -60);
  boosts = boosts.filter((item) => item.x + item.r > -60);

  for (const boost of boosts) boost.pulse += dt * 5;
  for (const star of stars) {
    star.x -= speed * dt * 0.025;
    if (star.x < -5) {
      star.x = width + 5;
      star.y = Math.random() * groundY * 0.72;
    }
  }

  particles = particles.filter((p) => p.life > 0);
  for (const p of particles) {
    p.life -= dt;
    p.x += p.vx * dt;
    p.y += p.vy * dt;
    p.vy += 600 * dt;
  }

  collide();
  scoreEl.textContent = Math.floor(score);
}

function collide() {
  const hitbox = {
    x: player.x + player.size * 0.14,
    y: player.y + player.size * 0.12,
    w: player.size * 0.72,
    h: player.size * 0.76
  };

  for (const obstacle of obstacles) {
    const box = {
      x: obstacle.x + obstacle.w * 0.12,
      y: obstacle.y + obstacle.h * 0.12,
      w: obstacle.w * 0.76,
      h: obstacle.h * 0.82
    };
    if (rectsOverlap(hitbox, box)) return endGame();
  }

  boosts = boosts.filter((boost) => {
    const dx = boost.x - (player.x + player.size / 2);
    const dy = boost.y - (player.y + player.size / 2);
    if (Math.hypot(dx, dy) < boost.r + player.size * 0.52) {
      speed += 80 * scale;
      score += 35;
      burst(boost.x, boost.y, "#32e889", 16);
      return false;
    }
    return true;
  });
}

function rectsOverlap(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

function endGame() {
  running = false;
  gameOver = true;
  shake = 12;
  burst(player.x + player.size / 2, player.y + player.size / 2, "#ff4d6d", 28);
  best = Math.max(best, Math.floor(score));
  localStorage.setItem(storageKey, String(best));
  bestEl.textContent = best;
  message.textContent = `Score ${Math.floor(score)}. Tap to run it back.`;
  playButton.textContent = "Restart";
  overlay.classList.remove("is-hidden");
  pauseMusic();
}

function burst(x, y, color, count) {
  for (let i = 0; i < count; i += 1) {
    const angle = Math.random() * Math.PI * 2;
    const force = 80 + Math.random() * 260;
    particles.push({
      x,
      y,
      vx: Math.cos(angle) * force,
      vy: Math.sin(angle) * force,
      life: 0.4 + Math.random() * 0.45,
      color
    });
  }
}

function draw() {
  const sx = shake ? (Math.random() - 0.5) * shake : 0;
  const sy = shake ? (Math.random() - 0.5) * shake : 0;
  ctx.save();
  ctx.translate(sx, sy);
  drawBackground();
  drawGround();
  drawBoosts();
  drawObstacles();
  drawPlayer();
  drawParticles();
  ctx.restore();
}

function drawBackground() {
  const sky = ctx.createLinearGradient(0, 0, 0, height);
  sky.addColorStop(0, "#080914");
  sky.addColorStop(0.55, "#151632");
  sky.addColorStop(1, "#12101d");
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, width, height);

  for (const star of stars) {
    ctx.globalAlpha = star.a;
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(star.x, star.y, star.r, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.globalAlpha = 1;

  ctx.fillStyle = "rgba(50, 232, 137, 0.08)";
  for (let x = -60; x < width + 80; x += 92 * scale) {
    ctx.fillRect(x, groundY - 150 * scale, 36 * scale, 150 * scale);
  }
}

function drawGround() {
  ctx.fillStyle = "#202340";
  ctx.fillRect(0, groundY, width, height - groundY);
  ctx.fillStyle = "#32e889";
  ctx.fillRect(0, groundY, width, 5 * scale);
  ctx.strokeStyle = "rgba(255,255,255,0.08)";
  ctx.lineWidth = 1;
  const grid = 38 * scale;
  const offset = -(performance.now() * 0.22 * scale) % grid;
  for (let x = offset; x < width; x += grid) {
    ctx.beginPath();
    ctx.moveTo(x, groundY);
    ctx.lineTo(x - 80 * scale, height);
    ctx.stroke();
  }
}

function drawPlayer() {
  ctx.save();
  ctx.translate(player.x + player.size / 2, player.y + player.size / 2);
  ctx.rotate(player.angle);
  ctx.fillStyle = player.color;
  ctx.fillRect(-player.size / 2, -player.size / 2, player.size, player.size);
  ctx.strokeStyle = "#fff4b8";
  ctx.lineWidth = 4 * scale;
  ctx.strokeRect(-player.size / 2 + 3, -player.size / 2 + 3, player.size - 6, player.size - 6);
  ctx.fillStyle = "#080914";
  ctx.fillRect(-player.size * 0.22, -player.size * 0.16, player.size * 0.14, player.size * 0.14);
  ctx.fillRect(player.size * 0.12, -player.size * 0.16, player.size * 0.14, player.size * 0.14);
  ctx.restore();
}

function drawObstacles() {
  for (const obstacle of obstacles) {
    if (obstacle.type === "spike") {
      ctx.fillStyle = "#ff4d6d";
      ctx.beginPath();
      ctx.moveTo(obstacle.x, groundY);
      ctx.lineTo(obstacle.x + obstacle.w / 2, obstacle.y);
      ctx.lineTo(obstacle.x + obstacle.w, groundY);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#ffb3c1";
      ctx.lineWidth = 2 * scale;
      ctx.stroke();
    } else {
      ctx.fillStyle = "#ff8f3d";
      ctx.fillRect(obstacle.x, obstacle.y, obstacle.w, obstacle.h);
      ctx.fillStyle = "rgba(0,0,0,0.2)";
      ctx.fillRect(obstacle.x + obstacle.w * 0.2, obstacle.y + obstacle.h * 0.2, obstacle.w * 0.6, obstacle.h * 0.6);
    }
  }
}

function drawBoosts() {
  for (const boost of boosts) {
    const r = boost.r + Math.sin(boost.pulse) * 3 * scale;
    ctx.fillStyle = "#32e889";
    ctx.beginPath();
    ctx.arc(boost.x, boost.y, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.85)";
    ctx.lineWidth = 3 * scale;
    ctx.stroke();
  }
}

function drawParticles() {
  for (const p of particles) {
    ctx.globalAlpha = Math.max(0, p.life);
    ctx.fillStyle = p.color;
    ctx.fillRect(p.x, p.y, 5 * scale, 5 * scale);
  }
  ctx.globalAlpha = 1;
}

function frame(time) {
  const dt = Math.min(0.033, (time - lastTime) / 1000 || 0);
  lastTime = time;
  update(dt);
  draw();
  requestAnimationFrame(frame);
}

async function playMusic() {
  if (!audioWanted) return;
  try {
    music.volume = 0.55;
    await music.play();
    soundButton.classList.add("is-on");
  } catch {
    soundButton.classList.remove("is-on");
  }
}

function pauseMusic() {
  music.pause();
  music.currentTime = 0;
}

soundButton.addEventListener("click", (event) => {
  event.stopPropagation();
  audioWanted = !audioWanted;
  soundButton.classList.toggle("is-on", audioWanted && !music.paused);
  if (audioWanted && running) playMusic();
  if (!audioWanted) pauseMusic();
});

playButton.addEventListener("click", reset);
window.addEventListener("pointerdown", (event) => {
  if (event.target.closest("button")) return;
  jump();
});
window.addEventListener("keydown", (event) => {
  if (event.code === "Space" || event.code === "ArrowUp") {
    event.preventDefault();
    jump();
  }
});
window.addEventListener("resize", resize);
window.addEventListener("orientationchange", resize);

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("sw.js").catch(() => {});
  });
}

bestEl.textContent = best;
scoreEl.textContent = "0";
resize();
requestAnimationFrame(frame);
