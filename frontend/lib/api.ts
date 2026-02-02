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

export async function generateOutlineFromTopic(topic: string): Promise<Slide[]> {
  const response = await fetch(`${API_BASE}/api/generate-outline`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ topic }),
  });

  if (!response.ok) {
    throw new Error("Failed to generate outline");
  }

  const data = await response.json();
  return data.slides;
}

export async function generateOutlineFromDocs(files: File[]): Promise<Slide[]> {
  const formData = new FormData();
  files.forEach((file) => {
    formData.append("files", file);
  });

  const response = await fetch(`${API_BASE}/api/generate-outline-from-docs`, {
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
