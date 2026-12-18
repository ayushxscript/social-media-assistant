const val = (id) => document.getElementById(id).value;

function el(tag, text, cls) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (cls) node.className = cls;
  return node;
}

// ---------- tabs ----------
document.querySelectorAll(".tab").forEach((button) => {
  button.addEventListener("click", () => {
    const name = button.dataset.tab;
    document.querySelectorAll(".tab").forEach((b) => b.classList.toggle("active", b === button));
    document.querySelectorAll(".panel").forEach((p) => p.classList.toggle("active", p.id === name));
    if (name === "history") loadHistory();
  });
});

// ---------- talking to the API ----------
async function api(method, path, body) {
  const response = await fetch(path, {
    method,
    headers: { "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });

  let data = null;
  try {
    data = await response.json();
  } catch (error) {
    // the answer was not JSON
  }

  if (!response.ok) {
    let detail = data && data.detail;
    if (Array.isArray(detail)) detail = detail.map((item) => item.msg).join("; ");
    throw new Error(detail || "Something went wrong (error " + response.status + ").");
  }
  return data;
}

// shows "working...", runs the job, shows the result or a clear error
async function run(outId, button, job) {
  const out = document.getElementById(outId);
  out.replaceChildren(el("p", "Working... this can take up to a minute.", "loading"));
  button.disabled = true;
  try {
    out.replaceChildren(await job());
  } catch (error) {
    out.replaceChildren(el("p", error.message, "error"));
  }
  button.disabled = false;
}

function makeTable(rows, columns, headings) {
  const wrap = el("div", undefined, "table-wrap");
  const table = el("table");
  const head = el("tr");
  headings.forEach((h) => head.appendChild(el("th", h)));
  table.appendChild(head);
  rows.forEach((row) => {
    const tr = el("tr");
    columns.forEach((col) => {
      const td = el("td");
      if (col === "label") {
        td.appendChild(el("span", row[col], "badge " + row[col]));
      } else {
        td.textContent = row[col];
      }
      tr.appendChild(td);
    });
    table.appendChild(tr);
  });
  wrap.appendChild(table);
  return wrap;
}

// ---------- Content Calendar ----------
document.getElementById("btnCalendar").addEventListener("click", (event) => {
  run("calOut", event.target, async () => {
    const result = await api("POST", "/calendar/generate", {
      business_name: val("c_name"),
      business_type: val("c_type"),
      target_audience: val("c_aud"),
      platform: val("c_plat"),
      goal: val("c_goal"),
      start_date: val("c_start"),
      end_date: val("c_end"),
      posts_per_week: Number(val("c_ppw")),
    });
    return makeTable(
      result.posts,
      ["date", "post_type", "topic", "idea", "call_to_action"],
      ["Date", "Type", "Topic", "Idea", "Call to action"]
    );
  });
});

// ---------- Caption Generator ----------
document.getElementById("btnCaptions").addEventListener("click", (event) => {
  run("capOut", event.target, async () => {
    const result = await api("POST", "/captions/generate", {
      business_name: val("p_name"),
      topic: val("p_topic"),
      platform: val("p_plat"),
      tone: val("p_tone"),
      num_options: Number(val("p_num")),
    });

    const box = el("div");
    result.captions.forEach((option, index) => {
      const card = el("div", undefined, "card");
      card.appendChild(el("b", "Option " + (index + 1)));
      card.appendChild(el("p", option.caption));
      const tags = option.hashtags.join(" ");
      card.appendChild(el("div", tags, "tags"));

      const copy = el("button", "Copy", "copy");
      copy.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(option.caption + "\n\n" + tags);
          copy.textContent = "Copied!";
        } catch (error) {
          copy.textContent = "Copy not allowed";
        }
      });
      card.appendChild(copy);
      box.appendChild(card);
    });
    return box;
  });
});

// ---------- Sentiment Analysis ----------
document.getElementById("s_file").addEventListener("change", (event) => {
  const file = event.target.files[0];
  if (!file) return;

  const reader = new FileReader();
  reader.onload = () => {
    const lines = reader.result.split(/\r?\n/).filter(Boolean);
    if (!lines.length) return;

    const header = lines[0].split(",").map((x) => x.trim().toLowerCase());
    let column = header.indexOf("comment");
    const body = column >= 0 ? lines.slice(1) : lines;
    if (column < 0) column = 0;

    document.getElementById("s_text").value = body
      .map((line) => line.split(",")[column].replace(/^"|"$/g, ""))
      .join("\n");
  };
  reader.readAsText(file);
});

document.getElementById("btnSentiment").addEventListener("click", (event) => {
  run("senOut", event.target, async () => {
    const comments = val("s_text").split("\n").map((x) => x.trim()).filter(Boolean);
    const result = await api("POST", "/sentiment/predict", { comments });

    const box = el("div");
    box.appendChild(el("p", result.observation, "observation"));

    const counts = el("div", undefined, "counts");
    ["Positive", "Negative", "Neutral"].forEach((label) => {
      const item = el("div", undefined, "count-box " + label);
      item.appendChild(el("b", String(result.counts[label])));
      item.appendChild(el("span", label));
      counts.appendChild(item);
    });
    box.appendChild(counts);

    box.appendChild(makeTable(result.results, ["label", "confidence", "comment"], ["Label", "Confidence", "Comment"]));
    return box;
  });
});

// ---------- History ----------
async function loadHistory() {
  const out = document.getElementById("hisOut");
  try {
    const items = await api("GET", "/history");
    if (!items.length) {
      out.replaceChildren(el("p", "Nothing saved yet.", "muted"));
      return;
    }
    const box = el("div");
    items.forEach((item) => {
      const details = document.createElement("details");
      details.appendChild(el("summary", "#" + item.id + " | " + item.module + " | " + item.created_at.slice(0, 19)));
      details.appendChild(el("pre", JSON.stringify(item.output, null, 2)));
      box.appendChild(details);
    });
    out.replaceChildren(box);
  } catch (error) {
    out.replaceChildren(el("p", error.message, "error"));
  }
}

// ---------- default dates: today and 6 days later ----------
document.getElementById("c_start").value = new Date().toISOString().slice(0, 10);
document.getElementById("c_end").value = new Date(Date.now() + 6 * 86400000).toISOString().slice(0, 10);