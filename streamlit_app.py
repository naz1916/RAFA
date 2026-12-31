"""First-aid RAG app (Streamlit). Loads the saved chunks; never re-parses or re-chunks the PDF."""
import os, time, json
import faiss, requests
import streamlit as st
import query_expansion as qe
import pandas as pd
from sentence_transformers import SentenceTransformer
chunk_name="chunks_v2H.csv"
CHUNKS = pd.read_csv(chunk_name, encoding="utf-8-sig", dtype={"pages": str}).to_dict("records")
CFG = {"system": open("prompt.txt", encoding="utf-8").read(),
       "abstain": "The requested information could not be found in the provided IFRC Guidelines 2025. "
                  "The guidelines do not appear to cover this topic",
       "embed_model": "BAAI/bge-small-en-v1.5",
       "query_prefix": "Represent this sentence for searching relevant passages: ",
       "rerank_model": "cohere/rerank-5-fast", "k": 20, "threshold": 0.60, "floor": 0.25, "max_chunks": 12}

@st.cache_resource(show_spinner="Loading your chunks (first run only)...")
def load_search():
    # Your saved chunks, in the same order. Only the vectors are computed here.
    model = SentenceTransformer(CFG["embed_model"], device="cpu")
    if os.path.exists("index.faiss"):              # your saved index: row i must be chunk i
        idx = faiss.read_index("index.faiss")
        assert idx.ntotal == len(CHUNKS) and idx.d == model.get_sentence_embedding_dimension(), \
            f"index.faiss does not match {chunk_name} or the embedding model"
    else:                                          # no saved index: build it from the CSV
        emb = model.encode([c["text"] for c in CHUNKS], batch_size=32, normalize_embeddings=True).astype("float32")
        idx = faiss.IndexFlatIP(emb.shape[1])
        idx.add(emb)

    def vector_search(question, k):
        qv = model.encode([CFG["query_prefix"] + question], normalize_embeddings=True).astype("float32")
        return [int(i) for i in idx.search(qv, k)[1][0] if i >= 0]

    qe.init(model, vector_search)
    return model, idx

embedder, index = load_search()

for name in ("OPENROUTER_API_KEY", "GEN_URL", "GEN_MODEL", "GEN_API_KEY"):
    if name in st.secrets:                         # keys pasted into Streamlit's Secrets box
        os.environ[name] = st.secrets[name]

OR_KEY = os.environ["OPENROUTER_API_KEY"]           # used for reranking
GEN_URL = os.getenv("GEN_URL", "https://openrouter.ai/api/v1/chat/completions")
GEN_MODEL = os.getenv("GEN_MODEL", "reflection/beam-1.0-501b-a23b")
GEN_KEY = os.getenv("GEN_API_KEY", OR_KEY)

def post(url, key, payload, timeout):
    r = requests.post(url, headers={"Authorization": f"Bearer {key}"}, json=payload, timeout=timeout)
    r.raise_for_status()
    return r.json()

def retrieve(question):
    ids = qe.candidate_search(question)[0]         # original top 20 + up to 10 from expansion
    res = post("https://openrouter.ai/api/v1/rerank", OR_KEY,
               {"model": CFG["rerank_model"], "query": question, "top_n": len(ids),
                "documents": [CHUNKS[i]["text"] for i in ids]}, 60)["results"]
    scored = sorted(((ids[x["index"]], x["relevance_score"]) for x in res), key=lambda t: -t[1])
    kept, status = [(i, s) for i, s in scored if s >= CFG["threshold"]], "confident"
    if not kept:
        if scored and scored[0][1] >= CFG["floor"]:
            kept, status = [scored[0]], "low_confidence"
        else:
            status = "abstain"
    return kept[:CFG["max_chunks"]], status, (scored[0][1] if scored else 0.0)

def generate(messages):
    """Streams the reply. Returns (text, seconds to first token, generation seconds, token usage)."""
    payload = {"model": GEN_MODEL, "messages": messages, "temperature": 0, "max_tokens": 5000, "stream": True}
    if "openrouter.ai" in GEN_URL:
        payload["reasoning"] = {"effort": "low"}
        if GEN_MODEL.startswith("reflection/"):
            payload["provider"] = {"only": ["reflection"], "allow_fallbacks": False}
    else:
        payload["stream_options"] = {"include_usage": True}
    t0, t_first, parts, usage = time.time(), None, [], {}
    with requests.post(GEN_URL, headers={"Authorization": f"Bearer {GEN_KEY}"}, json=payload,
                       stream=True, timeout=(10, 180)) as r:
        r.raise_for_status()
        for raw in r.iter_lines():
            line = raw.decode("utf-8", errors="replace").strip()
            if not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            if chunk.get("error"):
                raise RuntimeError(chunk["error"])
            usage = chunk.get("usage") or usage
            for choice in chunk.get("choices") or []:
                piece = (choice.get("delta") or {}).get("content")
                if piece:
                    t_first = t_first or time.time()
                    parts.append(piece)
    t1 = time.time()
    text = "".join(parts).split("</think>")[-1].strip()
    return text, (t_first or t1) - t0, t1 - t0, usage

def answer(question):
    """Returns (answer text, per-query info)."""
    question = question.strip()
    if not question:
        return "Please type a question.", ""
    try:
        t0 = time.time()
        kept, status, top = retrieve(question)
        t_retrieval = time.time() - t0
        ids = sorted(i for i, _ in kept)           # document order for the model
        first_token, gen_time, usage = 0.0, 0.0, {}
        if not ids:
            out = CFG["abstain"]
        else:
            context = "\n\n".join("[Source pages: %s] %s" % (CHUNKS[i]["pages"].replace(";", ", "),
                                                            CHUNKS[i]["text"]) for i in ids)
            out, first_token, gen_time, usage = generate(
                [{"role": "system", "content": CFG["system"]},
                 {"role": "user", "content": f"CONTEXT:\n{context}\n\nQUESTION: {question}"}])
        total = time.time() - t0
        n_in, n_out = usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0)
        topics = list(dict.fromkeys(CHUNKS[i]["topic"] for i, _ in kept))
        pages = sorted({int(CHUNKS[i]["pages"].split(";")[0]) for i in ids})
        info = "\n".join([
            f"Retrieval status: {status} | chunks kept: {len(ids)} | top rerank score: {top:.2f}",
            "Kept (chunk id: score): " + (", ".join(f"{i}: {s:.2f}" for i, s in kept) or "none"),
            f"Topics: {topics} | pages in the context: {pages}",
            f"Latency: {total:.2f} s | Time to first token: {t_retrieval + first_token:.2f} s | "
            f"Speed: {n_out / gen_time if gen_time else 0:.1f} tok/s",
            f"Tokens: {n_in} prompt + {n_out} generated = {n_in + n_out} total"])
        print(f"Q: {question}\n{info}\n" + "-" * 60)
        return out or "No answer was returned. Please try again.", info
    except Exception as e:
        print("ERROR:", repr(e))
        return "The service is unavailable right now. In an emergency, call your local emergency number.", ""

def show(msg):
    with st.chat_message(msg["role"]):
        st.markdown(msg["text"])
        if msg.get("info"):
            st.code(msg["info"], language=None, wrap_lines=True)

def chat_page():
    st.title("RAFA")
    st.caption("Reference only. In an emergency, call your local emergency number.")
    if not st.session_state.get("agreed"):
        st.info("**Before you start:** RAFA is for reference only. It does not replace emergency services, "
                "medical advice or certified first aid training. Do not type personal information.")
        if st.button("I understand and agree"):
            st.session_state["agreed"] = True
            st.rerun()
        return

    # Streamlit reruns this script on every message, so the history is kept in session_state.
    history = st.session_state.setdefault("history", [])
    for msg in history:
        show(msg)

    question = st.chat_input("Your first-aid question")
    if question:
        history.append({"role": "user", "text": question})
        show(history[-1])
        with st.spinner("Searching the guidelines..."):
            reply, info = answer(question)
        history.append({"role": "assistant", "text": reply, "info": info})
        show(history[-1])

def about_page():
    st.title("About RAFA")
    st.markdown("""
**RAFA** is a resuscitation and first aid assistant grounded in the
*International First Aid, Resuscitation and Education Guidelines 2025* by the IFRC.

### About the IFRC
The International Federation of Red Cross and Red Crescent Societies (IFRC) is a humanitarian
organization that brings together National Red Cross and Red Crescent Societies around the world.
The IFRC and its National Societies are leading providers of first aid and first aid training
(IFRC, n.d.). Its 2025 Guidelines set out the science and good practice behind first aid,
resuscitation and education (IFRC, 2025).

### Why this chatbot was created
RAFA was created to make information in the guidelines easier to retrieve. You ask a question in
everyday words, and it finds the relevant passages and answers with page citations.

### User agreement
By using RAFA, you understand that:
- It is for **reference only** and is not a substitute for emergency services, a health professional
  or certified first aid training.
- In an emergency, call your local emergency number first.
- Its answers are generated by AI and may be incomplete or wrong. Check important information
  against the guidelines.
- Your questions are sent to third-party AI services, so do not include personal information.
- It is not an official IFRC product.

### References
International Federation of Red Cross and Red Crescent Societies. (n.d.). *First aid*.
https://www.ifrc.org/our-work/health-and-care/first-aid

International Federation of Red Cross and Red Crescent Societies. (2025). *International first aid,
resuscitation and education guidelines 2025*.
https://www.ifrc.org/sites/default/files/2026-03/IFRC%20International%20First%20Aid,%20Resuscitation%20and%20Education%20Guidelines%202025.pdf
""")

st.navigation([st.Page(chat_page, title="Chat", default=True),
               st.Page(about_page, title="About")]).run()
