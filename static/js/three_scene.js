// Three.js Scene Setup for Background
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(
  75,
  window.innerWidth / window.innerHeight,
  0.1,
  1000,
);
const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });

renderer.setSize(window.innerWidth, window.innerHeight);
document.getElementById("bg-canvas").appendChild(renderer.domElement);

// Create Floating Particles
const particlesGeometry = new THREE.BufferGeometry();
const particlesCount = 500;
const posArray = new Float32Array(particlesCount * 3);

for (let i = 0; i < particlesCount * 3; i++) {
  posArray[i] = (Math.random() - 0.5) * 15;
}

particlesGeometry.setAttribute(
  "position",
  new THREE.BufferAttribute(posArray, 3),
);

const material = new THREE.PointsMaterial({
  size: 0.05,
  color: 0x00f2fe,
  transparent: true,
  opacity: 0.8,
});

const particlesMesh = new THREE.Points(particlesGeometry, material);
scene.add(particlesMesh);

// Create a Floating Icosahedron
const geometry = new THREE.IcosahedronGeometry(2, 0);
const materialMesh = new THREE.MeshPhongMaterial({
  color: 0x4facfe,
  wireframe: true,
  transparent: true,
  opacity: 0.3,
});
const icosahedron = new THREE.Mesh(geometry, materialMesh);
scene.add(icosahedron);

// Lighting
const pointLight = new THREE.PointLight(0xffffff, 1);
pointLight.position.set(5, 5, 5);
scene.add(pointLight);

camera.position.z = 5;

// Mouse Interaction
let mouseX = 0;
let mouseY = 0;

document.addEventListener("mousemove", (event) => {
  mouseX = event.clientX / window.innerWidth - 0.5;
  mouseY = event.clientY / window.innerHeight - 0.5;
});

// Animation Loop
function animate() {
  requestAnimationFrame(animate);

  icosahedron.rotation.y += 0.005;
  icosahedron.rotation.x += 0.005;

  particlesMesh.rotation.y = -mouseX * 0.5;
  particlesMesh.rotation.x = -mouseY * 0.5;

  renderer.render(scene, camera);
}

// Handle Window Resize
window.addEventListener("resize", () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});

animate();
