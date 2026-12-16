// Slow obsidian/silver mesh gradient with light grain (Paper Shaders, Apache-2.0).
import { ShaderMount, meshGradientFragmentShader, getShaderColorFromString,
  ShaderFitOptions } from '@paper-design/shaders'

export function mount(el, speed = 0.12) {
  const colors = ['#F5F3EF', '#F5F3EF', '#EDE7E0', '#DFE2E6', '#F0E4DA'].map(getShaderColorFromString)
  const sm = new ShaderMount(el, meshGradientFragmentShader, {
    u_colors: colors, u_colorsCount: colors.length,
    u_distortion: 0.75, u_swirl: 0.15, u_grainMixer: 0.0, u_grainOverlay: 0.04,
    u_fit: ShaderFitOptions.none, u_scale: 1, u_rotation: 0, u_offsetX: 0, u_offsetY: 0,
    u_originX: 0.5, u_originY: 0.5, u_worldWidth: 0, u_worldHeight: 0,
  }, undefined, speed, 0, 1, 1920 * 1080)
  new IntersectionObserver(([e]) => sm.setSpeed(e.isIntersecting ? speed : 0)).observe(el)
  return sm
}
