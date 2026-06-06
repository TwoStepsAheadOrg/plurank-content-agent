export type ContentType = "text" | "image" | "video";

export interface ContentBrief {
  brand: string;
  topic: string;
  objective: string;
  audience: string;
  channel: string;
  category: string;
  content_types: ContentType[];
  tone: string;
}

export interface ContentPackage {
  provider: string;
  model: string;
  brand: string;
  category: string;
  channel: string;
  strategy_summary: string;
  text_variants: Array<{
    headline: string;
    body: string;
    call_to_action: string;
  }>;
  image_prompts: Array<{
    title: string;
    prompt: string;
    negative_prompt: string;
    aspect_ratio: string;
  }>;
  video_briefs: Array<{
    title: string;
    hook: string;
    beat_sheet: string[];
    caption: string;
    duration_seconds: number;
  }>;
  safety_notes: string[];
}

export async function generatePackage(brief: ContentBrief): Promise<ContentPackage> {
  const response = await fetch("/api/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(brief)
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || "Failed to generate package");
  }

  return (await response.json()) as ContentPackage;
}
