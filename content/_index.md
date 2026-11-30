---
title: 'CVAT API Cookbook'
type: docs
bookToC: false
---

<div class="cb-hero">
  <p class="cb-eyebrow">Unofficial community project</p>
  <h1>CVAT API Cookbook</h1>
  <p class="cb-lead">Tested recipes for the CVAT REST API, the Python SDK and Postman. Every recipe was run against CVAT Online.</p>
  <p>
    <a class="cb-btn cb-btn-primary" href="docs/01_get_a_token/">Start with recipe 1</a>
    <a class="cb-btn cb-btn-outline" href="https://github.com/Cydo73/cvat-api-cookbook">View on GitHub</a>
  </p>
</div>

<div class="cb-grid">
  <a class="cb-card" href="docs/01_get_a_token/">
    <span class="cb-num">1</span>
    <h3>Get a token</h3>
    <p>Create a personal access token and check that it works.</p>
  </a>
  <a class="cb-card" href="docs/02_list_with_pagination/">
    <span class="cb-num">2</span>
    <h3>List with pagination</h3>
    <p>Read tasks one page at a time and understand the paging fields.</p>
  </a>
  <a class="cb-card" href="docs/03_filter_lists/">
    <span class="cb-num">3</span>
    <h3>Filter lists</h3>
    <p>Find the tasks you need with JSON Logic filters.</p>
  </a>
  <a class="cb-card" href="docs/04_create_a_task/">
    <span class="cb-num">4</span>
    <h3>Create a task</h3>
    <p>Upload images and create a task with the Python SDK.</p>
  </a>
  <a class="cb-card" href="docs/05_export_annotations/">
    <span class="cb-num">5</span>
    <h3>Export annotations</h3>
    <p>Download a task as a COCO file.</p>
  </a>
</div>

<div class="cb-note">
Each recipe has the same parts: the goal, what you need, cURL, Postman, the Python SDK, what you should see, and the problems I hit. The examples were run on CVAT Online, and anything I did not test is marked as not covered.
</div>
