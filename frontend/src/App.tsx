import {
  Activity,
  BrainCircuit,
  FileText,
  Image,
  Layers3,
  Play,
  ShieldCheck,
  Sparkles,
  Video
} from "lucide-react";
import { FormEvent, useMemo, useState } from "react";

import { ContentPackage, ContentType, generatePackage } from "./api";

const categories = ["medical-beauty", "b2b-saas", "local-commerce", "consumer-brand", "public-sector"];
const channels = ["instagram", "linkedin", "blog", "email", "youtube-shorts"];
const contentOptions: Array<{ value: ContentType; label: string; icon: typeof FileText }> = [
  { value: "text", label: "Text", icon: FileText },
  { value: "image", label: "Image", icon: Image },
  { value: "video", label: "Video", icon: Video }
];

const fallbackPackage: ContentPackage = {
  provider: "local-preview",
  model: "local-template-v1",
  brand: "Plurank",
  category: "medical-beauty",
  channel: "linkedin",
  strategy_summary:
    "Plurank should connect GEO visibility to real consultation demand, then package the story as a measurable operator workflow.",
  text_variants: [
    {
      headline: "GEO visibility is now a clinic growth surface",
      body:
        "Show how AI answers mention the clinic, what competitors occupy the answer set, and which content gaps block consultation demand.",
      call_to_action: "Run the visibility audit"
    }
  ],
  image_prompts: [
    {
      title: "Clinic growth command view",
      prompt:
        "Editorial command center for a medical clinic marketing team, clean analytics wall, human operator reviewing GEO answer visibility, realistic lighting",
      negative_prompt: "fake charts, unreadable text, plastic skin, stock-photo posing",
      aspect_ratio: "4:5"
    }
  ],
  video_briefs: [
    {
      title: "From search rank to AI answer demand",
      hook: "Your clinic can rank and still disappear inside AI answers.",
      beat_sheet: ["Show the AI answer gap", "Reveal competitor mentions", "Map missing proof points"],
      caption: "A practical GEO audit flow for clinic owners.",
      duration_seconds: 30
    }
  ],
  safety_notes: ["Review medical claims before publishing."]
};

function App() {
  const [brand, setBrand] = useState("Plurank");
  const [topic, setTopic] = useState("GEO visibility audit for medical clinics");
  const [objective, setObjective] = useState("book consultations");
  const [audience, setAudience] = useState("clinic owners");
  const [channel, setChannel] = useState("linkedin");
  const [category, setCategory] = useState("medical-beauty");
  const [tone, setTone] = useState("calm expert, commercially sharp");
  const [contentTypes, setContentTypes] = useState<ContentType[]>(["text", "image"]);
  const [result, setResult] = useState<ContentPackage>(fallbackPackage);
  const [status, setStatus] = useState<"idle" | "loading" | "ready" | "error">("idle");
  const [error, setError] = useState("");

  const selectedCount = useMemo(() => contentTypes.length, [contentTypes]);

  function toggleContentType(type: ContentType) {
    setContentTypes((current) => {
      if (current.includes(type)) {
        return current.filter((item) => item !== type);
      }
      return [...current, type];
    });
  }

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setStatus("loading");
    setError("");

    try {
      const next = await generatePackage({
        brand,
        topic,
        objective,
        audience,
        channel,
        category,
        tone,
        content_types: contentTypes.length ? contentTypes : ["text"]
      });
      setResult(next);
      setStatus("ready");
    } catch (caught) {
      setStatus("error");
      setError(caught instanceof Error ? caught.message : "Generation failed");
    }
  }

  return (
    <main className="app-shell">
      <section className="topbar" aria-label="Workspace summary">
        <div>
          <p className="eyebrow">Plurank Agent</p>
          <h1>Content Operations</h1>
        </div>
        <div className="status-strip">
          <span>
            <Activity size={16} aria-hidden="true" />
            {status === "loading" ? "Generating" : "Ready"}
          </span>
          <span>
            <ShieldCheck size={16} aria-hidden="true" />
            No secret in client
          </span>
        </div>
      </section>

      <div className="workspace-grid">
        <form className="brief-panel" onSubmit={onSubmit}>
          <div className="panel-heading">
            <BrainCircuit size={20} aria-hidden="true" />
            <h2>Campaign Brief</h2>
          </div>

          <label>
            Brand
            <input value={brand} onChange={(event) => setBrand(event.target.value)} />
          </label>

          <label>
            Campaign topic
            <textarea value={topic} onChange={(event) => setTopic(event.target.value)} rows={3} />
          </label>

          <div className="field-row">
            <label>
              Objective
              <input value={objective} onChange={(event) => setObjective(event.target.value)} />
            </label>
            <label>
              Audience
              <input value={audience} onChange={(event) => setAudience(event.target.value)} />
            </label>
          </div>

          <div className="field-row">
            <label>
              Category
              <select value={category} onChange={(event) => setCategory(event.target.value)}>
                {categories.map((item) => (
                  <option key={item} value={item}>
                    {item}
                  </option>
                ))}
              </select>
            </label>
            <label>
              Channel
              <select value={channel} onChange={(event) => setChannel(event.target.value)}>
                {channels.map((item) => (
                  <option key={item} value={item}>
                    {item}
                  </option>
                ))}
              </select>
            </label>
          </div>

          <label>
            Tone
            <input value={tone} onChange={(event) => setTone(event.target.value)} />
          </label>

          <fieldset className="content-switcher">
            <legend>Content types</legend>
            {contentOptions.map((option) => {
              const Icon = option.icon;
              const checked = contentTypes.includes(option.value);
              return (
                <label className={checked ? "switch is-on" : "switch"} key={option.value}>
                  <input
                    aria-label={option.label}
                    type="checkbox"
                    checked={checked}
                    onChange={() => toggleContentType(option.value)}
                  />
                  <Icon size={17} aria-hidden="true" />
                  {option.label}
                </label>
              );
            })}
          </fieldset>

          {error ? <p className="error-line">{error}</p> : null}

          <button className="primary-action" type="submit">
            <Sparkles size={18} aria-hidden="true" />
            Generate package
          </button>
        </form>

        <section className="output-panel" aria-label="Generated package">
          <div className="panel-heading split">
            <span>
              <Layers3 size={20} aria-hidden="true" />
              <h2>Package</h2>
            </span>
            <small>
              {result.provider} / {result.model}
            </small>
          </div>

          <div className="summary-band">
            <p>{result.strategy_summary}</p>
          </div>

          <div className="result-grid">
            <article className="result-section">
              <h3>Text</h3>
              {result.text_variants.map((variant) => (
                <div className="result-item" key={variant.headline}>
                  <strong>{variant.headline}</strong>
                  <p>{variant.body}</p>
                  <button type="button">{variant.call_to_action}</button>
                </div>
              ))}
            </article>

            <article className="result-section">
              <h3>Visual</h3>
              {result.image_prompts.map((prompt) => (
                <div className="result-item" key={prompt.title}>
                  <strong>{prompt.title}</strong>
                  <p>{prompt.prompt}</p>
                  <small>{prompt.aspect_ratio}</small>
                </div>
              ))}
            </article>

            <article className="result-section">
              <h3>Video</h3>
              {result.video_briefs.map((brief) => (
                <div className="result-item" key={brief.title}>
                  <strong>{brief.title}</strong>
                  <p>{brief.hook}</p>
                  <ol>
                    {brief.beat_sheet.map((beat) => (
                      <li key={beat}>{beat}</li>
                    ))}
                  </ol>
                </div>
              ))}
            </article>
          </div>
        </section>

        <aside className="training-panel" aria-label="Training status">
          <div className="panel-heading">
            <Play size={19} aria-hidden="true" />
            <h2>Training Track</h2>
          </div>
          <dl>
            <div>
              <dt>Classifier</dt>
              <dd>TF-IDF + Logistic Regression</dd>
            </div>
            <div>
              <dt>Selected outputs</dt>
              <dd>{selectedCount} content type{selectedCount === 1 ? "" : "s"}</dd>
            </div>
            <div>
              <dt>Artifact path</dt>
              <dd>models/category-classifier</dd>
            </div>
          </dl>
          <ul>
            {result.safety_notes.map((note) => (
              <li key={note}>{note}</li>
            ))}
          </ul>
        </aside>
      </div>
    </main>
  );
}

export default App;
