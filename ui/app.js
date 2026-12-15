/* The browser sends questions only. Python performs all inference. */
(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const input = $("demo-query-input");
  const form = $("demo-query-form");
  const submit = form.querySelector('button[type="submit"]');
  const chips = [...document.querySelectorAll(".sample-chip")];
  const tabs = [...document.querySelectorAll(".demo-tab")];
  const samples = {
    chaste: "Which instrument on Vikram measures lunar temperature?",
    libs: "What does LIBS carried by Pragyan measure?",
    ilsa: "What does ILSA carried by Vikram measure?",
    apxs: "What does APXS carried by Pragyan measure?"
  };
  let names = {}, currentResult = null, pending = null, ready = false, firstRender = true, completedId = null;
  let timeout;
  const make = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text !== undefined && text !== null) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const name = id => names[id] || id || "Unknown";
  const safeLink = (url, text) => {
    try {
      const u = new URL(url);
      if (!["https:", "http:"].includes(u.protocol)) return make("span", text || url);
      const a = make("a", text || url);
      a.href = u.href; a.target = "_blank"; a.rel = "noopener noreferrer";
      return a;
    } catch (_) { return make("span", text || "Unavailable"); }
  };
  const send = (type, data={}) => window.parent.postMessage({isStreamlitMessage:true,type,...data},"*");
  const resize = () => send("streamlit:setFrameHeight", {height:Math.max(320,window.innerHeight)});
  function selectTab(index, focus=false) {
    tabs.forEach((t,i) => {
      const active = index === i;
      t.setAttribute("aria-selected", String(active)); t.tabIndex = active ? 0 : -1;
      t.classList.toggle("bg-surface-container-lowest",active);
      t.classList.toggle("text-primary",active);
      t.classList.toggle("shadow-sm",active);
      t.classList.toggle("text-on-surface-variant",!active);
      $(t.getAttribute("aria-controls")).hidden = !active;
    });
    if (focus) tabs[index].focus();
  }
  tabs.forEach((t,i) => {
    t.addEventListener("click",()=>selectTab(i));
    t.addEventListener("keydown",e=>{
      if (["ArrowRight","ArrowLeft","Home","End"].includes(e.key)) {
        e.preventDefault();
        selectTab(e.key==="Home"?0:e.key==="End"?tabs.length-1:(i+(e.key==="ArrowRight"?1:tabs.length-1))%tabs.length,true);
      }
    });
  });
  function clearResults() {
    currentResult = null;
    $("demo-warning").hidden = true;
    $("demo-warning").textContent = "";
    $("demo-source-url").textContent = "No sources yet";
    $("demo-graph").replaceChildren();
    $("demo-triples-list").replaceChildren(make("p","No graph paths to display.","empty"));
    $("demo-passage-text").replaceChildren(make("p","No source passages to display.","empty"));
    $("demo-counts").textContent = "";
    $("debug-output").hidden = true;
    $("input-json").textContent = "";
    $("output-json").textContent = "";
    $("demo-result-question").textContent = "";
  }
  function setBusy(busy) {
    submit.disabled = busy || !ready;
    chips.forEach(c=>{c.disabled=busy || !ready;});
    submit.querySelector("span:last-child").textContent = busy ? "Running…" : "Run Query";
    form.setAttribute("aria-busy",String(busy));
  }
  function displayError(message,status="error") {
    clearResults();
    $("demo-badge").dataset.status = status;
    $("demo-badge").textContent = status==="unsupported_question" ? "Unsupported question" : "Unable to run";
    $("demo-answer-text").textContent = message;
  }
  function request(question) {
    if (!ready || pending) return;
    const q = question.trim();
    if (!q) { input.reportValidity(); return; }
    input.value=q;
    chips.forEach(c=>c.classList.toggle("active",samples[c.dataset.sampleKey]===q));
    clearResults(); selectTab(0);
    $("demo-badge").textContent="Running inference";
    delete $("demo-badge").dataset.status;
    $("demo-answer-text").textContent="Loading graph paths and checking source evidence…";
    $("demo-result-question").textContent=q;
    pending = globalThis.crypto?.randomUUID?.() || Date.now()+"-"+Math.random();
    setBusy(true);
    send("streamlit:setComponentValue", {dataType:"json",value:{request_id:pending,question:q}});
    timeout=setTimeout(()=>{
      pending=null;setBusy(false);
      displayError("The backend did not respond. Check PowerShell for errors and try again.");
    },30000);
  }
  form.addEventListener("submit",e=>{e.preventDefault();request(input.value);});
  chips.forEach(c=>c.addEventListener("click",()=>request(samples[c.dataset.sampleKey])));
  function renderGraph(paths) {
    const graph=$("demo-graph"), triples=$("demo-triples-list");
    graph.replaceChildren();triples.replaceChildren();
    if (!paths.length) {
      triples.append(make("p","No complete graph paths returned.","empty"));return;
    }
    const seenPaths=new Set(),seenEdges=new Set();
    paths.forEach(p=>{
      const pathKey=[p.spacecraft_id,p.instrument_id,p.observable_id].join("|");
      const flag=p.pair_2_id==="P104"||p.edge_2_id==="BE014";
      if(!seenPaths.has(pathKey)){
        seenPaths.add(pathKey);
        const row=make("div",null,"graph-path");
        row.append(make("span",name(p.spacecraft_id),"graph-node"),
          make("span","carries →","graph-arrow"),
          make("span",name(p.instrument_id),"graph-node instrument"),
          make("span",(flag?"⚠ ":"")+"measures →","graph-arrow"+(flag?" flag":"")),
          make("span",name(p.observable_id),"graph-node observable"));
        graph.append(row);
      }
      [[p.edge_1_id,"carries",p.spacecraft_id,p.instrument_id,p.pair_1_id],[p.edge_2_id,"measures",p.instrument_id,p.observable_id,p.pair_2_id]].forEach(([id,rel,sub,obj,pair])=>{
        if(seenEdges.has(id))return;
        seenEdges.add(id);
        const flagged=pair==="P104"||id==="BE014",card=make("div",null,"triple-card"+(flagged?" warning":""));
        card.append(make("small",rel.toUpperCase()+" · "+id+(flagged?" · KNOWN ERROR":"")),make("span",name(sub)+" → "+name(obj)));
        triples.append(card);
      });
    });
  }
  function renderEvidence(paths) {
    const panel=$("demo-passage-text"), links=$("demo-source-url");
    panel.replaceChildren();links.replaceChildren();
    const seenUrls=new Set();
    if(!paths.length){panel.append(make("p","No source passages returned.","empty"));links.textContent="No sources returned";return;}
    paths.forEach((p,i)=>{
      (p.evidence||[]).forEach(ev=>{
        const card=make("div",null,"evidence-card");
        card.append(make("small", "Path "+(i+1)+" · Hop "+ev.hop+" · "+ev.edge_id+" · "+ev.sentence_id),
          make("p",ev.passage),safeLink(ev.source_url,"Open original source ↗"));
        panel.append(card);
        if(ev.source_url&&!seenUrls.has(ev.source_url)){
          seenUrls.add(ev.source_url); links.append(safeLink(ev.source_url,ev.source_url));
        }
      });
    });
    if(!seenUrls.size)links.textContent="No sources returned";
  }
  function renderResult(packet) {
    clearResults(); selectTab(0);
    const r=packet.response||{};
    const paths=Array.isArray(r.paths)?r.paths:[];
    currentResult=r;
    const status=packet.review_required?"needs_review":r.status||"error";
    const labels={supported_candidate:"Candidate answer",needs_review:"Manual review required",insufficient_evidence:"Insufficient evidence",unsupported_question:"Unsupported question",invalid_input:"Invalid input",error:"Unable to run"};
    $("demo-badge").dataset.status=status;
    $("demo-badge").textContent=labels[status]||status;
    $("demo-result-question").textContent=r.question||"";
    // The original response remains visible for transparent review; never label a known wrong candidate verified.
    $("demo-answer-text").textContent=r.status==="supported_candidate" ? (r.answer||"No answer") : (r.error||r.answer||"No supported answer.");
    $("demo-counts").textContent=paths.length+" path records · "+(r.evidence_ids||[]).length+" source sentences";
    if(packet.review_required){
      $("demo-warning").hidden=false;
      $("demo-warning").textContent="Known P104 semantic error: this candidate contains ChaSTE → measures → seismicity, which is not supported by the passage. The raw model response is shown for review; do not treat it as a verified answer.";
    }
    renderGraph(paths); renderEvidence(paths);
    $("debug-output").hidden=false;
    $("input-json").textContent=JSON.stringify(packet.record??null,null,2);
    $("output-json").textContent=JSON.stringify(r,null,2);
  }
  $("download-json").addEventListener("click",()=>{
    if(!currentResult)return;
    const url=URL.createObjectURL(new Blob([JSON.stringify(currentResult,null,2)],{type:"application/json"}));
    const a=make("a"); a.href=url;a.download="astra_inference_result.json";document.body.append(a);a.click();a.remove();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
  function updateKnowledgeBase(data) {
    if(!data)return;
    names=data.names||{};
    const counts=data.counts||{};
    $("kb-summary").textContent=(counts.entities??0)+" entities · "+(counts.accepted??0)+" accepted edge records · "+(counts.rejected??0)+" rejected edge records · "+(counts.candidates??0)+" candidate pairs";
    const body=$("kb-rows");body.replaceChildren();
    (data.edges||[]).forEach(edge=>{
      const row=make("tr");
      const flagged=edge.pair_id==="P104"||edge.edge_id==="BE014";
      if(flagged)row.className="flagged";
      [name(edge.subject_id),edge.relation,name(edge.object_id),edge.edge_id+(flagged?" · review":"")].forEach(v=>row.append(make("td",v)));
      body.append(row);
    });
  }
  setBusy(false);
  window.addEventListener("message",event=>{
    if(event.source!==window.parent||event.data?.type!=="streamlit:render")return;
    const args=event.data.args||{};
    if(firstRender){updateKnowledgeBase(args.graph);firstRender=false;}
    ready=!event.data.disabled;
    if(args.packet&&args.packet.request_id!==completedId&&(!pending||args.packet.request_id===pending)){
      completedId=args.packet.request_id;
      clearTimeout(timeout);pending=null;
      if(!input.value)input.value=args.packet.response?.question||"";
      renderResult(args.packet);
    }
    setBusy(Boolean(pending));resize();
  });
  window.addEventListener("resize",resize);
  send("streamlit:componentReady",{apiVersion:1});
  resize();
  // When the HTML is opened outside Streamlit, it remains a design preview, not a fake query app.
  if(window.parent===window){
    $("demo-answer-text").textContent="Launch with python -m streamlit run app.py to connect the live inference pipeline.";
    $("kb-summary").textContent="Launch Streamlit to inspect the real graph.";
  }
})();
