(function(){
const { AnimationMixer, LoopRepeat } = window.THREE;

/** One controller per independently loaded GLTF. update(dt) uses seconds. */
class FigurenController {
  constructor(gltf, { random = Math.random } = {}) {
    this.root = gltf.scene;
    this.mixer = new AnimationMixer(this.root);
    this.random = random;
    this.time = 0;
    this.nextBlink = 2 + random() * 3;
    this.blinkStart = -100;
    this.speech = { open: 0, round: 0, wide: 0 };
    this.targets = new Map();
    this.root.traverse(o => {
      if (!o.isMesh) return;
      o.castShadow = true;
      o.receiveShadow = true;
      for (const [name, index] of Object.entries(o.morphTargetDictionary || {})) {
        if (!this.targets.has(name)) this.targets.set(name, []);
        this.targets.get(name).push([o, index]);
      }
    });
    this.actions = gltf.animations.map(clip => ({ clip, action: this.mixer.clipAction(clip) }));
    this.idle = this.actions.find(x => /idle/i.test(x.clip.name));
    this.walk = this.actions.find(x => /gehen|walk/i.test(x.clip.name));
    this.setWalking(false, 0);
  }
  setWalking(walking, fade = 0.2) {
    const next = walking ? this.walk : this.idle;
    if (!next || next === this.active) return false;
    next.action.reset().setLoop(LoopRepeat, Infinity).setEffectiveWeight(1).fadeIn(fade).play();
    this.active?.action.fadeOut(fade);
    this.active = next;
    return true;
  }
  /** Basic amplitude-driven speech; no phoneme recognition or synthesized voice. */
  setSpeech(open = 0, round = 0, wide = 0) {
    const clamp = x => Math.max(0, Math.min(1, Number.isFinite(x) ? x : 0));
    this.speech = { open: clamp(open), round: clamp(round), wide: clamp(wide) };
  }
  setMorph(name, value) {
    for (const [o, i] of this.targets.get(name) || []) o.morphTargetInfluences[i] = value;
  }
  update(dt) {
    dt = Math.max(0, Math.min(0.1, Number.isFinite(dt) ? dt : 0));
    this.time += dt;
    this.mixer.update(dt);
    if (this.time >= this.nextBlink) {
      this.blinkStart = this.time;
      this.nextBlink = this.time + 2.5 + this.random() * 3.5;
    }
    const b = (this.time - this.blinkStart) / 0.18;
    this.setMorph('Blinzeln', b >= 0 && b <= 1 ? Math.sin(Math.PI * b) ** 2 : 0);
    this.setMorph('Atmen', 0.5 + 0.5 * Math.sin(this.time * 1.65));
    this.setMorph('JawOpen', this.speech.open);
    this.setMorph('MouthRound', this.speech.round);
    this.setMorph('MouthWide', this.speech.wide);
  }
  dispose() {
    this.mixer.stopAllAction();
    this.mixer.uncacheRoot(this.root);
    const geometries = new Set(), materials = new Set(), textures = new Set(), skeletons = new Set();
    this.root.traverse(o => {
      if (o.geometry) geometries.add(o.geometry);
      if(o.skeleton)skeletons.add(o.skeleton);
      for (const m of (Array.isArray(o.material) ? o.material : [o.material])) {
        if (!m) continue;
        materials.add(m);
        for (const v of Object.values(m)) if (v?.isTexture) textures.add(v);
      }
    });
    skeletons.forEach(x => { if(x.dispose)x.dispose(); });
    textures.forEach(x => { if(x.image?.close)x.image.close(); x.dispose(); }); materials.forEach(x => x.dispose()); geometries.forEach(x => x.dispose());
    if(this.root.parent)this.root.parent.remove(this.root);
  }
}

window.HistorischeFigurenController=FigurenController;
})();
