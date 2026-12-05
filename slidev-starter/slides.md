---
theme: default
title: Talk title
colorSchema: light
aspectRatio: 16/9
transition: fade
fonts:
  sans: Mali
  mono: JetBrains Mono
  provider: none
---

# Talk title

## Subtitle · Author · Date

<!-- Topic colour: edit --sd-accent in style.css -->

---
layout: default
---

# Definition

<Theorem type="definition" title="Continuity">

A map $f\colon X\to Y$ is continuous at $x_0$ if for every $\varepsilon>0$ there is $\delta>0$ such that $d(x,x_0)<\delta \Rightarrow d(f(x),f(x_0))<\varepsilon$.

</Theorem>

<v-click>

The quantifier order matters: $\delta$ may depend on $\varepsilon$ **and** on $x_0$.

</v-click>

---
layout: statement
---

# Theorem (Main result)

$$\norm{Tx}\le \norm{T}\,\norm{x}$$

---

# A proof, step by step

$$ {1|2|3|all}
\begin{aligned}
\abs{f(x)-f(y)} &= \abs{\int_y^x f'(t)\,\dd t} \\
&\le \int_y^x \abs{f'(t)}\,\dd t \\
&\le M\,\abs{x-y}
\end{aligned}
$$

<v-click>

<span v-mark.underline.orange>Lipschitz</span> with constant $M$.

</v-click>

---

# Explore the graph

<Plot fn="a*sin(b*x)" :params="{a:[0,3,1], b:[1,5,1]}" :domain="[-6.3,6.3]" :range="[-3.2,3.2]" caption="Drag the sliders to change the amplitude and frequency." />

---

# Explore the geometry

<Geo :points="[[-3,-1],[3,-1],[0,3]]" :shapes="['polygon','circumcircle','centroid']" caption="Drag the vertices A, B, C." />

---
layout: end
---

# Thank you
