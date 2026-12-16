// Logo in liquid metal (Paper Shaders, Apache-2.0), vanilla, no React.
import { ShaderMount, liquidMetalFragmentShader, toProcessedLiquidMetal,
  getShaderColorFromString, ShaderFitOptions, LiquidMetalShapes } from '@paper-design/shaders'

export async function mount(el, src, speed = 0.6) {
  const { pngBlob } = await toProcessedLiquidMetal(src)
  const img = new Image()
  img.src = URL.createObjectURL(pngBlob)
  await img.decode()
  const sm = new ShaderMount(el, liquidMetalFragmentShader, {
    u_colorBack: getShaderColorFromString('#00000000'),
    u_colorTint: getShaderColorFromString('#FFFFFF'),
    u_image: img, u_isImage: true, u_shape: LiquidMetalShapes.none,
    u_repetition: 2, u_shiftRed: 0.25, u_shiftBlue: 0.25, u_contour: 0.4,
    u_softness: 0.12, u_distortion: 0.06, u_angle: 70,
    u_fit: ShaderFitOptions.contain, u_scale: 1, u_rotation: 0,
    u_offsetX: 0, u_offsetY: 0, u_originX: 0.5, u_originY: 0.5,
    u_worldWidth: 0, u_worldHeight: 0,
  }, undefined, speed, 0, 2, undefined, ['u_image'])
  // Pause when off screen
  new IntersectionObserver(([e]) => sm.setSpeed(e.isIntersecting ? speed : 0)).observe(el)
  return sm
}
