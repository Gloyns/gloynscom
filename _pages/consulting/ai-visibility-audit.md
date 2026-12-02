---
layout: default
title: AI Visibility Audit
seo_title: "AI Visibility Audit - How ChatGPT and Google Describe Your Brand"
description: "A one-off audit of what ChatGPT and Google's AI tell people about your brand: whether you're recommended, how you're described, what's wrong and what to fix first."
image: /images/andrew-gloyns.jpg
permalink: /consulting/ai-visibility-audit/
service_name: "AI Visibility Audit"
service_type: "AI Visibility Audit"
service_description: "A one-off audit of how ChatGPT and Google's AI Overviews and AI Mode represent a brand: visibility, recommendation, sentiment, accuracy and the sources behind each answer, with a prioritised plan to fix what's wrong."
client_logos:
  - name: SEEK
    image: /images/seek-logo-f.webp
  - name: Bupa
    image: /images/bupa-logo-f2.webp
  - name: Movember
    image: /images/movember-logo-f.webp
  - name: Victorian Government
    image: /images/vic-gov-logo-f.webp
  - name: ANZ
    image: /images/anz-logo-f.webp
compare:
  - { label: "Mention and visibility scores", tool: "yes", audit: "yes" }
  - { label: "Every answer read by a person", tool: "no", audit: "yes" }
  - { label: "Errors checked against your real facts", tool: "no", audit: "yes" }
  - { label: "Sources traced to specific pages", tool: "Sometimes", audit: "yes" }
  - { label: "Fixes ranked by impact and effort", tool: "Generic", audit: "yes" }
  - { label: "A walkthrough with your team", tool: "no", audit: "yes" }
faqs:
  - q: "What is an AI visibility audit?"
    a: "A review of what ChatGPT and Google's AI say when your customers ask about your category, your brand and your competitors. It covers whether you appear, whether you're recommended, how you're described, whether it's accurate and which sources the answers draw on."
  - q: "Why only ChatGPT and Google?"
    a: "They're where most people ask. I'd rather measure two platforms properly than spread the same effort thinly across five."
  - q: "How is this different from an AI visibility tool?"
    a: "A tool gives you scores and mention counts. I read the answers, check them against the facts, trace where they come from and tell you what to fix first. I use tracking tools in my own work. I just don't sell one, so there's no subscription waiting at the end of the advice."
  - q: "Can you change what ChatGPT says about us?"
    a: "Not directly, and anyone who says they can is overselling. AI answers are built from the sources the platforms read and trust. The audit shows which sources shape what's said about you, and the fixes target those: your own pages, reviews, directories, comparison articles and press."
  - q: "How much does it cost and how long does it take?"
    a: "Typically AU$1,500 to AU$3,000 + GST. Both the price and the time depend on scope: how many products, services and customer personas we're covering, which usually means 100 to 1,000 prompts. I'll quote once we've agreed the scope, so you know the cost before we start. Most audits take about a week."
  - q: "What happens after the audit?"
    a: "You get a plan your team can run with. If you'd like help running it, that's my <a href=\"/consulting/ai-search-visibility/\">AI search visibility</a> work."
---

<div class="sl">

<section class="sl-hero">
  <div class="container">
    <div class="sl-hero__inner">
      <div class="sl-hero__text">
        <h1 class="sl-hero__title">What is AI telling people about your brand?</h1>
        <p class="sl-hero__lead">ChatGPT and Google are answering your customers' questions right now. Sometimes they recommend you. Sometimes they send people to a competitor, or describe you with facts that went out of date a year ago.</p>
        <p class="sl-hero__lead">The AI visibility audit shows you what's being said, where it comes from and what to fix first.</p>
        <div class="sl-hero__buttons">
          <a href="/contact/" class="sl-btn sl-btn--primary">Ask about an audit</a>
          <a href="#how-it-works" class="sl-btn sl-btn--outline">How it works</a>
        </div>
        <div class="sl-hero__bio sl-hero__bio--face"><img class="sl-hero__face" src="/images/andrew-gloyns-face.webp" alt="Andrew Gloyns" width="64" height="64"><p>I'm Andrew Gloyns, an independent SEO and AI search consultant with 15+ years' experience. I lead organic and AI search strategy for brands including Bupa, Movember and SEEK, and I read every answer in the audit myself.</p></div>
      </div>
      <div class="sl-hero__media sl-hero__media--visual">
        <div class="sl-hero__chart sl-answer" aria-hidden="true">
          <div class="sl-hero__chart-head"><strong>ChatGPT</strong><span>Example answer</span></div>
          <p class="sl-answer__prompt">Best project management tool for a small agency?</p>
          <p class="sl-answer__text">Popular choices are <b>Competitor A</b> and <b>Competitor B</b>. <b>Your brand</b> is also an option, though some users find it expensive at $49 a month.</p>
          <div class="sl-answer__tags">
            <span class="sl-answer__tag">Mentioned</span>
            <span class="sl-answer__tag sl-answer__tag--bad">Not recommended</span>
            <span class="sl-answer__tag sl-answer__tag--bad">Old pricing</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sl-logos" aria-label="Clients">
  <div class="container">
    <div class="sl-logos__inner">
      <p class="sl-logos__label">Trusted by</p>
      <ul class="sl-logos__list">
        {% for logo in page.client_logos %}<li><img class="sl-logos__image" src="{{ logo.image }}" alt="{{ logo.name }}" width="112" height="56" loading="lazy"></li>{% endfor %}
      </ul>
    </div>
  </div>
</section>

<section class="sl-section">
  <div class="container">
    <p class="sl-eyebrow">What the audit looks at</p>
    <h2 class="sl-title">Every AI answer tells you five things about your brand.</h2>
    <div class="sl-anatomy">
      <div class="sl-mock" aria-label="An example ChatGPT answer, annotated">
        <div class="sl-mock__head"><strong>ChatGPT</strong><span>Example answer</span></div>
        <p class="sl-mock__prompt">Which project management tool should a small agency use?</p>
        <p class="sl-mock__answer">For small agencies, <b>Competitor A</b><span class="sl-mark">2</span> is the most popular choice thanks to its simple client portals. <b>Competitor B</b> is a cheaper alternative. <b>Your brand</b><span class="sl-mark">1</span> is also worth a look, though reviewers often say it's <span class="sl-mock__flag">hard to set up</span><span class="sl-mark">3</span> and it <span class="sl-mock__flag">costs $49 a month</span><span class="sl-mark">4</span>.</p>
        <p class="sl-mock__sources">Sources<span class="sl-mark">5</span><span class="sl-mock__source">reddit.com</span><span class="sl-mock__source">g2.com</span><span class="sl-mock__source">competitor-a.com</span></p>
      </div>
      <ol class="sl-points">
        <li><span class="sl-mark">1</span><div><h3>Are you in the answer?</h3><p class="sl-muted">Whether you appear when customers ask about your category, and for which questions.</p></div></li>
        <li><span class="sl-mark">2</span><div><h3>Who gets recommended first?</h3><p class="sl-muted">Where you sit in the answer, who's put ahead of you and the reasons AI gives for it.</p></div></li>
        <li><span class="sl-mark">3</span><div><h3>How are you described?</h3><p class="sl-muted">The words AI uses about you, and the strengths and weaknesses it keeps repeating.</p></div></li>
        <li><span class="sl-mark">4</span><div><h3>Is it true?</h3><p class="sl-muted">Old prices, discontinued products, features you dropped, claims you'd never make.</p></div></li>
        <li><span class="sl-mark">5</span><div><h3>Where does it come from?</h3><p class="sl-muted">The reviews, forums, articles and pages each answer draws on. That's where the fixes are.</p></div></li>
      </ol>
    </div>
  </div>
</section>

<section class="sl-section sl-section--alt">
  <div class="container">
    <p class="sl-eyebrow">Who it's for</p>
    <h2 class="sl-title">Usually one of these three situations.</h2>
    <div class="sl-cards">
      <div class="sl-card">
        <div class="sl-mini" aria-hidden="true">
          <p class="sl-mini__label">AI visibility score</p>
          <p class="sl-mini__big">34%</p>
          <span class="sl-mini__tag sl-mini__tag--neutral">So what?</span>
        </div>
        <h3 class="sl-card__title">You've got a dashboard and no idea what to do with it</h3>
        <p class="sl-card__text">A tool says your AI visibility is 34%. Is that good? Why is it 34? What does your team do on Monday? The audit answers those.</p>
      </div>
      <div class="sl-card">
        <div class="sl-mini" aria-hidden="true">
          <p class="sl-mini__label">Google AI Overview</p>
          <p>"Your brand's basic cover doesn't include ambulance."</p>
          <span class="sl-mini__tag">Wrong</span>
        </div>
        <h3 class="sl-card__title">You're in a category where accuracy matters</h3>
        <p class="sl-card__text">Health, insurance, finance, legal. When AI gets your cover, fees or terms wrong, people make real decisions based on it.</p>
      </div>
      <div class="sl-card">
        <div class="sl-mini" aria-hidden="true">
          <p class="sl-mini__label">ChatGPT</p>
          <p>"Plans start at $29 a month."</p>
          <span class="sl-mini__tag">Changed in March</span>
        </div>
        <h3 class="sl-card__title">Something changed and AI hasn't caught up</h3>
        <p class="sl-card__text">A rebrand, new pricing, a product change or a merger. AI answers can keep describing the old version of you for months.</p>
      </div>
    </div>
  </div>
</section>

<section class="sl-section sl-dark">
  <div class="container">
    <div class="sl-dark__head">
      <h2 class="sl-title">What a finished audit tells you.</h2>
      <p class="sl-dark__intro">An example for a made-up brand. Every number comes with the reason behind it and what to do about it.</p>
    </div>
    <div class="sl-stats sl-stats--four">
      <div class="sl-stat"><p class="sl-stat__num">41%</p><p class="sl-stat__label">of answers mention the brand at all</p></div>
      <div class="sl-stat"><p class="sl-stat__num">12%</p><p class="sl-stat__label">recommend it first</p></div>
      <div class="sl-stat"><p class="sl-stat__num">7</p><p class="sl-stat__label">factual errors, two of them about price</p></div>
      <div class="sl-stat"><p class="sl-stat__num">Reddit</p><p class="sl-stat__label">is the source AI leans on most when it describes the brand</p></div>
    </div>
  </div>
</section>

<section class="sl-section sl-section--tight-bottom">
  <div class="container">
    <p class="sl-eyebrow">What I measure</p>
    <h2 class="sl-title">ChatGPT and Google, measured properly.</h2>
    <div class="sl-cols">
      <div>
        <h3>Two platforms</h3>
        <p class="sl-muted">ChatGPT, and Google's AI Overviews and AI Mode. They're where most people ask, and I'd rather measure two platforms well than five loosely.</p>
      </div>
      <div>
        <h3>Built around your customers</h3>
        <p class="sl-muted">The prompt set is built around who your customers actually are and the problems they're trying to solve, from their first question through to comparing you with competitors. It's typically 100 to 1,000 prompts, depending on how many products, services and customer personas we're covering. You review it before anything runs.</p>
      </div>
      <div>
        <h3>Run more than once</h3>
        <p class="sl-muted">AI answers change from one ask to the next, so a single run proves very little. Each prompt is run three times, and I report what comes up consistently.</p>
      </div>
    </div>
  </div>
</section>

<section class="sl-section">
  <div class="container">
    <h2 class="sl-title">How the audit compares with an AI visibility tool.</h2>
    <table class="sl-compare">
      <thead><tr><th scope="col"><span class="screen-reader-text">What you get</span></th><th scope="col">AI visibility tool</th><th scope="col">The audit</th></tr></thead>
      <tbody>
        {% for row in page.compare %}<tr><th scope="row">{{ row.label }}</th>{% for cell in (1..2) %}{% if cell == 1 %}{% assign v = row.tool %}{% else %}{% assign v = row.audit %}{% endif %}<td>{% if v == "yes" %}<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#006d77" stroke-width="2.5" role="img" aria-label="Yes"><path d="M4 12l5 5L20 6"></path></svg>{% elsif v == "no" %}<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#a0a6b0" stroke-width="2.5" role="img" aria-label="No"><path d="M6 6l12 12M18 6L6 18"></path></svg>{% else %}<span class="sl-compare__partial">{{ v }}</span>{% endif %}</td>{% endfor %}</tr>
        {% endfor %}
      </tbody>
    </table>
    <p class="sl-note"><strong>I use tracking tools in my own work. I just don't sell one.</strong> So there's no subscription waiting at the end of the advice.</p>
  </div>
</section>

<section class="sl-section sl-section--alt" id="how-it-works">
  <div class="container">
    <p class="sl-eyebrow">How the audit works</p>
    <h2 class="sl-title">From first call to plan in about a week.</h2>
    <div class="sl-how">
      <ol class="sl-steps">
        <li class="sl-step"><span class="sl-step__num">1</span><div><h3>A first call</h3><p class="sl-muted">Your category, your competitors and what you most want to know. I'll tell you if an audit is the right fit.</p></div></li>
        <li class="sl-step"><span class="sl-step__num">2</span><div><h3>The prompt set</h3><p class="sl-muted">I build the prompts around who your customers are and the problems they're trying to solve. You check them before anything runs.</p></div></li>
        <li class="sl-step"><span class="sl-step__num">3</span><div><h3>Run and read</h3><p class="sl-muted">The prompts run across ChatGPT and Google. I read the answers, check the facts and trace the sources.</p></div></li>
        <li class="sl-step"><span class="sl-step__num">4</span><div><h3>Walkthrough and plan</h3><p class="sl-muted">I take your team through what I found and hand over a plan in priority order.</p></div></li>
      </ol>
      <div class="sl-deliverables">
        <h3>What you get</h3>
        <ul>
          <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#006d77" stroke-width="2.5" aria-hidden="true"><path d="M4 12l5 5L20 6"></path></svg>Where you appear, and where competitors appear instead</li>
          <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#006d77" stroke-width="2.5" aria-hidden="true"><path d="M4 12l5 5L20 6"></path></svg>How often you're recommended, and why or why not</li>
          <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#006d77" stroke-width="2.5" aria-hidden="true"><path d="M4 12l5 5L20 6"></path></svg>How you're described, including anything that's wrong</li>
          <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#006d77" stroke-width="2.5" aria-hidden="true"><path d="M4 12l5 5L20 6"></path></svg>The sources behind the answers</li>
          <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#006d77" stroke-width="2.5" aria-hidden="true"><path d="M4 12l5 5L20 6"></path></svg>A prioritised plan for your content, PR and web teams</li>
        </ul>
        <p class="sl-deliverables__price">Typically AU$1,500 to AU$3,000 + GST, depending on how many products, services and personas we cover. I'll quote once we've agreed the scope, so you know the cost before we start.</p>
      </div>
    </div>
  </div>
</section>

<section class="sl-section">
  <div class="container">
    <div class="sl-faq">
      <div class="sl-faq__intro">
        <h2 class="sl-title">Questions about the audit</h2>
        <p class="sl-muted">Something else on your mind? <a href="/contact/">Ask me directly.</a></p>
      </div>
      <div class="sl-faq__list">
        {% for f in page.faqs %}<details{% if forloop.first %} open{% endif %}><summary>{{ f.q }}</summary><p class="sl-faq__answer">{{ f.a }}</p></details>{% endfor %}
      </div>
    </div>
  </div>
</section>

<section class="sl-closing">
  <div class="container">
    <div class="sl-closing__inner">
      <div class="sl-closing__text">
        <h2>Want to know what AI is telling your customers?</h2>
        <p>You work with me, nobody else.</p>
      </div>
      <a href="/contact/" class="sl-btn sl-btn--light">Ask about an audit</a>
    </div>
  </div>
</section>

</div>
