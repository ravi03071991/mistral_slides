const API_BASE = "http://localhost:8000";

export interface Slide {
  layout: string;
  title?: string;
  subtitle?: string;
  bullets?: string[];
  left?: string[];
  right?: string[];
  number?: string;
  description?: string;
  quote?: string;
  attribution?: string;
}

export interface Theme {
  id: string;
  name: string;
  bg_primary: string;
  accent: string;
  gradient: boolean;
}

export interface Provider {
  id: string;
  name: string;
  available: boolean;
  models: string[];
  default_model: string;
}

export async function generateOutlineFromTopic(topic: string, provider?: string): Promise<Slide[]> {
  const response = await fetch(`${API_BASE}/api/generate-outline`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ topic, provider }),
  });

  if (!response.ok) {
    throw new Error("Failed to generate outline");
  }

  const data = await response.json();
  return data.slides;
}

export async function generateOutlineFromDocs(files: File[], provider?: string): Promise<Slide[]> {
  const formData = new FormData();
  files.forEach((file) => {
    formData.append("files", file);
  });

  const url = new URL(`${API_BASE}/api/generate-outline-from-docs`);
  if (provider) {
    url.searchParams.set("provider", provider);
  }

  const response = await fetch(url.toString(), {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error("Failed to generate outline from documents");
  }

  const data = await response.json();
  return data.slides;
}

export async function generatePptx(slides: Slide[], theme: string): Promise<Blob> {
  const response = await fetch(`${API_BASE}/api/generate-pptx`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ slides, theme }),
  });

  if (!response.ok) {
    throw new Error("Failed to generate presentation");
  }

  return response.blob();
}

export async function generatePdf(slides: Slide[], theme: string): Promise<Blob> {
  const response = await fetch(`${API_BASE}/api/generate-pdf`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ slides, theme }),
  });

  if (!response.ok) {
    throw new Error("Failed to generate PDF");
  }

  return response.blob();
}

export async function getThemes(): Promise<Theme[]> {
  const response = await fetch(`${API_BASE}/api/themes`);
  if (!response.ok) {
    throw new Error("Failed to fetch themes");
  }
  const data = await response.json();
  return data.themes;
}

export async function getProviders(): Promise<Provider[]> {
  const response = await fetch(`${API_BASE}/api/providers`);
  if (!response.ok) {
    throw new Error("Failed to fetch providers");
  }
  const data = await response.json();
  return data.providers;
}
