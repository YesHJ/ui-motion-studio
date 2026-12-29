# 八种交互的接入参考

以下时长、弹簧参数是调试起点。按实际距离、交互频率和目标平台微调。库名链接指向项目仓库，组件 API 以项目锁定版本为准。Animate UI 和 React Bits 的仓库许可含 Commons Clause，分发前核对适用条款及组件附带声明。演示用原创实现，未打包上游组件源码。

## 01 · [Liquid Glass React](https://github.com/rdev/liquid-glass-react)

React 客户端用 `import LiquidGlass from 'liquid-glass-react'`，把导航或按钮放进 `<LiquidGlass displacementScale={38} blurAmount={0.08}>…</LiquidGlass>`。背景应有可辨识的纹理或轮廓。先在静止状态调对比度，再增加边缘折射。把指针响应限制在可见区域。仓库注明 Safari 和 Firefox 对位移支持有限，保留不依赖折射的底色、描边与清晰标签。示例用 SVG 位移滤镜采样自有背景，不读取任意跨域图像。

## 02 · [Motion](https://github.com/motiondivision/motion)

从 `motion/react` 导入 `motion`。让数据决定最终尺寸，给同排受影响的项都启用 [layout](https://motion.dev/docs/react-layout-animations)。例如：

```tsx
<motion.section layout transition={{ layout: { type: 'spring', stiffness: 360, damping: 32, mass: 1 } }}>
  <motion.h3 layout="position">{title}</motion.h3>
</motion.section>
```

重复渲染用稳定 ID。文字被压扁时只动画位置。若已有 CSS 宽度过渡，避免两套机制同时驱动尺寸。连续切换时观察相邻面板和焦点是否一起移动。

## 03 · [NumberFlow](https://github.com/barvian/number-flow)

按技术栈选择 [框架适配包](https://number-flow.barvian.me/)。React 用 `import NumberFlow from '@number-flow/react'` 和 `<NumberFlow value={percent} />`。数值用 number，明确输入是 0–1 还是 0–100。数字启用等宽数字，给最大位数预留宽度，独立单位放在固定列。局部滚轮和进度环共享真实目标，先试 420–650 ms。检查 9→10、99→100 和降值。读屏只播报有意义的整值，避免每帧播报。离线样例是两位数，业务中处理三位数应扩展位数或直接使用库。

## 04 · [dnd kit](https://github.com/clauderic/dnd-kit)

先看 [迁移指南](https://dndkit.com/react/guides/migration/)。新版 `@dnd-kit/react` 的 `DragDropProvider` 配 `@dnd-kit/react/sortable` 的 [useSortable({ id, index })](https://dndkit.com/react/hooks/use-sortable/)，行节点绑定返回的 ref。旧版 `@dnd-kit/core` 的 `DndContext` 配 `@dnd-kit/sortable` 的 `SortableContext`、`useSortable` 和 `arrayMove`。沿用已有代际的事件结构。

拖动开始记住原序列，悬停预览空位，松手后按稳定 ID 提交一次。新 API 检查 `event.canceled`，旧 API 处理取消和空的 over。异步提交失败恢复原序并提示。手柄支持键盘，移动端仅限制手柄的触摸滚动。跟手元素无延迟，周围项试 160–220 ms。

## 05 · [Animate UI](https://github.com/imskyleen/animate-ui)

[Switch](https://animate-ui.com/docs/primitives/radix-ui/switch) 可用 `@animate-ui/react/primitives/radix-ui` 的 `Switch.Root` 与 `Switch.Thumb`。已有本地注册表组件则复用其封装。将 checked 和 onCheckedChange 接到受控值，标签可点击，滑块试 180–260 ms 轻回弹。等待态和完成态由业务按钮维护，固定图标占位，提交期间防重复，失败显示原因并保留重试入口。不要把示例中的保存计时器用于业务。

## 06 · [React Bits](https://github.com/DavidHDev/react-bits)

按项目语言和样式系统选择 [Split Text](https://reactbits.dev/text-animations/split-text) 或 [Aurora](https://reactbits.dev/backgrounds/aurora) 的变体，检查所选源码需要的依赖。按字素分割，中文短标题可从每字延迟 30 ms、单字 380 ms 开始。长句改按词或行，保留整句的可访问名称。控制背景亮度，离屏暂停，降低动态效果时保持文字完整可见，背景使用静帧。

## 07 · [Magic UI](https://github.com/magicuidesign/magicui)

按项目组件目录接入 [Animated Circular Progress Bar](https://magicui.design/docs/components/animated-circular-progress-bar)，实际导入路径看生成文件。取真实进度，未知总量时用不定进度。复制反馈可配已有按钮和轻量粒子效果，自行接入 `await navigator.clipboard.writeText(text)`。只在显式操作中写入，成功后显示勾，失败或环境不支持时展示可选中文本与重试。连续点击用操作编号防止旧结果覆盖新结果。

## 08 · [Bézier Easing](https://github.com/gre/bezier-easing)

CSS 能直接表达时使用 `transition: transform 240ms cubic-bezier(.2,.8,.2,1)`。需要 JS 驱动画布时用 `import BezierEasing from 'bezier-easing'`，在动画外创建 `const ease = BezierEasing(.2,.8,.2,1)`，逐帧传入归一化时间得到进度。控制点横坐标在 0–1 内，纵坐标可用于回弹，透明度和百分比等受限属性需裁剪。离线编辑器将两轴都限制在 0–1，按时间反求曲线参数，再计算位移。调试时保持同一距离和时长，只改控制点。
