---
permalink: /
layout: archive
title: "About Me"
description: "Yunqing Liu (刘云清) — Senior Researcher at Tencent and Ph.D. at The Hong Kong Polytechnic University (PolyU). Researching AI for Science, Quantitative Research, and Game Foundation Models."
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
  {% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
  {% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign gsUrl = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<section class="intro-block">
  <p>
    I am a <strong>Senior Researcher</strong> at <strong>Tencent</strong> (through the <em>Project UP Talent Program / 青云计划</em>) and a <strong>Ph.D.</strong> at the Department of Computing (COMP), The Hong Kong Polytechnic University (PolyU) <img class="inline-logo" src="/images/polyu_logo.png" alt="PolyU">, supervised by <a href="https://wenqifan03.github.io/" target="_blank" rel="noopener noreferrer">Prof. Wenqi Fan</a> and <a href="https://www4.comp.polyu.edu.hk/~csqli/" target="_blank" rel="noopener noreferrer">Chair Prof. Qing Li</a>.
  </p>
  <p>
    My research focuses on <strong>AI for Science</strong> (molecular and protein representation learning, geometric generative modeling), <strong>Quantitative Research</strong>, and <strong>Game Foundation Models</strong>. I welcome research collaborations and discussions — feel free to reach out via email.
  </p>
  <div class="interest-tags">
    <span class="interest-tag"><i class="fas fa-atom" aria-hidden="true"></i> AI for Science</span>
    <span class="interest-tag"><i class="fas fa-dna" aria-hidden="true"></i> Molecular &amp; Protein Modeling</span>
    <span class="interest-tag"><i class="fas fa-chart-line" aria-hidden="true"></i> Quantitative Research</span>
    <span class="interest-tag"><i class="fas fa-gamepad" aria-hidden="true"></i> Game Foundation Models</span>
  </div>
</section>

<section class="home-section" id="publications">
  <div class="section-heading-row">
    <h2 class="section-heading">Publications</h2>
    <a class="scholar-badge-link" href="https://scholar.google.com/citations?user=x8cAD_EAAAAJ" target="_blank" rel="noopener noreferrer" aria-label="Google Scholar Citations">
      <img src="https://img.shields.io/endpoint?url={{ gsUrl | url_encode }}&logo=Google%20Scholar&labelColor=f1f5f9&color=1e3a8a&style=flat&label=citations" alt="Google Scholar Citations">
    </a>
  </div>

  {% assign selected_count = site.data.publications | where: "selected", true | size %}
  {% assign total_count = site.data.publications | size %}

  <div class="pub-controls" role="region" aria-label="Filter publications">
    <div class="pub-tabs" role="tablist">
      <button type="button" class="pub-tab is-active" role="tab" aria-selected="true" data-pub-mode="selected">
        Selected <span class="pub-count">{{ selected_count }}</span>
      </button>
      <button type="button" class="pub-tab" role="tab" aria-selected="false" data-pub-mode="all">
        All Publications <span class="pub-count">{{ total_count }}</span>
      </button>
    </div>
    <div class="pub-topics" aria-label="Filter by topic">
      <button type="button" class="topic-pill is-active" data-pub-topic="all">All</button>
      <button type="button" class="topic-pill" data-pub-topic="molecule">Molecule</button>
      <button type="button" class="topic-pill" data-pub-topic="protein">Protein</button>
      <button type="button" class="topic-pill" data-pub-topic="llm">LLM &amp; Graph</button>
      <button type="button" class="topic-pill" data-pub-topic="chemistry">Chemistry</button>
    </div>
  </div>

  <div class="pub-list" id="pub-list" data-mode="selected">
    {% for pub in site.data.publications %}
      {% include publication-card.html pub=pub %}
    {% endfor %}
  </div>
</section>

<section class="home-section" id="experience">
  <h2 class="section-heading">Working Experience</h2>
  <div class="exp-list">
    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/hunyuan.png" alt="Tencent" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">Senior Researcher</h3>
          <p class="exp-card__org">Tencent · Project UP Talent Program (青云计划)</p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2026.08 – Present</span>
          <span class="exp-card__loc">Shenzhen</span>
        </div>
      </div>
    </div>

    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/JoinQuant_logo.png" alt="JoinQuant" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">AI &amp; Quantitative Researcher</h3>
          <p class="exp-card__org">JoinQuant</p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2026.04 – 2026.08</span>
          <span class="exp-card__loc">Beijing</span>
        </div>
      </div>
    </div>

    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/polyu_logo.png" alt="The Hong Kong Polytechnic University" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">Research Assistant</h3>
          <p class="exp-card__org">Department of Computing, The Hong Kong Polytechnic University</p>
          <p class="exp-card__advisor">Advisors: <a href="https://wenqifan03.github.io/" target="_blank" rel="noopener noreferrer">Prof. Wenqi Fan</a> and <a href="https://www4.comp.polyu.edu.hk/~csqli/" target="_blank" rel="noopener noreferrer">Chair Prof. Qing Li</a></p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2022.10 – 2023.01</span>
          <span class="exp-card__loc">Hong Kong</span>
        </div>
      </div>
    </div>

    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/CAS_logo.png" alt="Institute of Software, CAS" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">Research Assistant</h3>
          <p class="exp-card__org">State Key Laboratory of Computer Science (<a href="http://lcs.ios.ac.cn/" target="_blank" rel="noopener noreferrer">SKLCS</a>), Institute of Software, CAS</p>
          <p class="exp-card__advisor">Advisors: <a href="https://lei-zhendong.github.io/" target="_blank" rel="noopener noreferrer">Dr. Zhendong Lei</a> and <a href="http://lcs.ios.ac.cn/~caisw/" target="_blank" rel="noopener noreferrer">Prof. Shaowei Cai</a></p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2020.12 – 2021.05</span>
          <span class="exp-card__loc">Beijing</span>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="home-section" id="education">
  <h2 class="section-heading">Education</h2>
  <div class="exp-list">
    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/polyu_logo.png" alt="The Hong Kong Polytechnic University" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">Ph.D. in Computing</h3>
          <p class="exp-card__org">The Hong Kong Polytechnic University (PolyU)</p>
          <p class="exp-card__advisor">Advisors: <a href="https://wenqifan03.github.io/" target="_blank" rel="noopener noreferrer">Prof. Wenqi Fan</a> and <a href="https://www4.comp.polyu.edu.hk/~csqli/" target="_blank" rel="noopener noreferrer">Chair Prof. Qing Li</a></p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2023.01 – Present</span>
        </div>
      </div>
    </div>

    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/uoe_log.png" alt="University of Edinburgh" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">M.Sc. in Computer Science</h3>
          <p class="exp-card__org">The University of Edinburgh</p>
          <p class="exp-card__advisor">Advisor: <a href="https://polgreen.github.io/" target="_blank" rel="noopener noreferrer">Prof. Elizabeth Polgreen</a></p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2021.09 – 2022.11</span>
        </div>
      </div>
    </div>

    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/whu_logo.png" alt="Wuhan University" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">B.Eng. in Computer Science and Technology</h3>
          <p class="exp-card__org">Wuhan University</p>
          <p class="exp-card__advisor">Advisor: <a href="https://jszy.whu.edu.cn/liuhuajun/en/index.htm" target="_blank" rel="noopener noreferrer">Prof. Huajun Liu</a></p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2017.09 – 2020.06</span>
        </div>
      </div>
    </div>

    <div class="exp-card">
      <div class="exp-card__logo">
        <img src="/images/whu_logo.png" alt="Wuhan University" loading="lazy" decoding="async">
      </div>
      <div class="exp-card__content">
        <div class="exp-card__body">
          <h3 class="exp-card__role">B.Sc. in Chemistry</h3>
          <p class="exp-card__org">Wuhan University</p>
          <p class="exp-card__advisor">Advisors: <a href="https://scholar.google.com/citations?user=wItc-JoAAAAJ" target="_blank" rel="noopener noreferrer">Prof. Chien-Wei Chiang</a> and <a href="https://scholar.google.com/citations?user=whD3aKoAAAAJ" target="_blank" rel="noopener noreferrer">Prof. Aiwen Lei</a></p>
        </div>
        <div class="exp-card__meta">
          <span class="exp-card__period">2016.09 – 2020.06</span>
        </div>
      </div>
    </div>
  </div>
</section>
